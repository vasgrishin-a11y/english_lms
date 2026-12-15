"""Общие представления: маршрутизация по ролям, защищённые файлы, здоровье.

Файлы никогда не отдаются по сырому пути из URL: имя сначала разрешается в
запись БД, затем проверяется роль и принадлежность, и только потом открывается
файл. Скачивание — всегда attachment; inline-превью разрешено только для
изображений и аудио с повторной проверкой сигнатуры.
"""

import logging
import tempfile
from pathlib import Path

from django.conf import settings
from django.contrib.auth import views as auth_views
from django.contrib.auth.decorators import login_required
from django.db import connection
from django.http import FileResponse, Http404, JsonResponse
from django.shortcuts import redirect
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_GET

from . import audience
from .decorators import get_user_role
from .models import Assignment, Feedback, Profile, QuestionResponse, Submission
from .search import student_suggest, teacher_suggest
from .validators import audio_content_matches

logger = logging.getLogger(__name__)


class PasswordChangeView(auth_views.PasswordChangeView):
    """Смена пароля самим пользователем.

    Пароль, который учитель выдал ученику, после этого больше не действует —
    и не должен показываться учителю как актуальный, поэтому запись стирается.
    """

    def form_valid(self, form):
        response = super().form_valid(form)
        profile = getattr(self.request.user, "profile", None)
        if profile is not None:
            profile.forget_password()
        return response


IMAGE_TYPES = {
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".gif": "image/gif",
    ".webp": "image/webp",
}
AUDIO_TYPES = {
    ".mp3": "audio/mpeg",
    ".wav": "audio/wav",
    ".m4a": "audio/mp4",
    ".aac": "audio/aac",
    ".ogg": "audio/ogg",
    ".webm": "audio/webm",
}
PREVIEW_TYPES = {**IMAGE_TYPES, **AUDIO_TYPES}
#: Magic-байты только для картинок. Аудио проверяется через mutagen
#: (см. _signature_matches), чтобы не отбраковывать валидные, но не попавшие
#: в узкий список форматы записи.
PREVIEW_SIGNATURES = {
    ".png": (b"\x89PNG\r\n\x1a\n",),
    ".jpg": (b"\xff\xd8\xff",),
    ".jpeg": (b"\xff\xd8\xff",),
    ".gif": (b"GIF87a", b"GIF89a"),
    ".webp": (b"RIFF",),
}


def _add_validation_errors(form, error):
    if hasattr(error, "message_dict"):
        for field, errors in error.message_dict.items():
            form.add_error(field if field in form.fields else None, errors)
    else:
        form.add_error(None, error)


@login_required
@require_GET
def suggest(request):
    """Подсказки поиска: только объекты из БД, в контексте роли и экрана."""
    query = request.GET.get("q", "")
    scope = request.GET.get("scope", "")
    if get_user_role(request.user) == Profile.Role.TEACHER:
        items = teacher_suggest(scope, query)
    else:
        items = student_suggest(scope, query, request.user)
    return JsonResponse({"items": items})


@login_required
@require_GET
def dashboard(request):
    """Единая точка входа: учитель — в консоль, ученик — на свою главную."""
    if get_user_role(request.user) == Profile.Role.TEACHER:
        return redirect("teacher_home")
    return redirect("student_home")


def _resolve_private_file(request, name):
    """Найти файл по имени из БД и проверить доступ. Возвращает FileField или None.

    Файл ищется по имени, поэтому кандидатов всегда несколько строк. Раньше доступ
    ученика проверялся фильтром ``Assignment.objects.visible(user=...)`` — огромный
    ``visibility_q`` собирался заново на каждый запрос ``<img>`` и ``<audio>`` и
    выполнялся шесть раз внутри одного запроса. Теперь строки аудитории читаются
    одним UNION-запросом на всех кандидатов (см. :class:`lms.audience.AudienceRules`).
    """
    from .models import AssignmentAttachment, FeedbackAudioComment

    teacher = get_user_role(request.user) == Profile.Role.TEACHER
    materials = list(
        Assignment.objects.filter(material_file=name).select_related(
            "topic__block", "topic__chapter__block"
        )
    )
    attachments = list(
        AssignmentAttachment.objects.filter(file=name).select_related(
            "assignment__topic__block", "assignment__topic__chapter__block"
        )
    )
    attempts = list(
        Submission.objects.filter(file_answer=name).select_related(
            "assignment__topic__block", "assignment__topic__chapter__block"
        )
    )
    feedback = list(
        Feedback.objects.filter(audio_comment=name).select_related(
            "submission__assignment__topic__block", "submission__assignment__topic__chapter__block"
        )
    )
    # Голосовые комментарии проверки лежат отдельной моделью: без них ученик
    # получал 404 на каждую запись, кроме самой первой (историческое поле).
    voice_comments = list(
        FeedbackAudioComment.objects.filter(audio=name).select_related(
            "feedback__submission__assignment__topic__block",
            "feedback__submission__assignment__topic__chapter__block",
        )
    )
    items = list(
        QuestionResponse.objects.filter(file_answer=name).select_related(
            "assignment__topic__block", "assignment__topic__chapter__block"
        )
    )
    if teacher:
        for row, field in (
            (materials, "material_file"),
            (attachments, "file"),
            (attempts, "file_answer"),
            (feedback, "audio_comment"),
            (voice_comments, "audio"),
            (items, "file_answer"),
        ):
            if row:
                return getattr(row[0], field)
        return None

    student = request.user
    assignments = (
        [*materials]
        + [row.assignment for row in attachments]
        + [row.assignment for row in attempts]
        + [row.submission.assignment for row in feedback]
        + [row.feedback.submission.assignment for row in voice_comments]
        + [row.assignment for row in items]
    )
    rules = audience.AudienceRules(student, [item for item in assignments if item is not None])

    def allowed(assignment):
        return assignment is not None and rules.allows(assignment)

    for assignment in materials:
        if allowed(assignment):
            return assignment.material_file
    for attachment in attachments:
        if allowed(attachment.assignment):
            return attachment.file
    for attempt in attempts:
        if attempt.student_id == student.pk and allowed(attempt.assignment):
            return attempt.file_answer
    for row in feedback:
        if row.submission.student_id == student.pk and allowed(row.submission.assignment):
            return row.audio_comment
    for row in voice_comments:
        submission = row.feedback.submission
        if submission.student_id == student.pk and allowed(submission.assignment):
            return row.audio
    for row in items:
        if row.student_id == student.pk and allowed(row.assignment):
            return row.file_answer
    return None


def _signature_matches(name, file):
    extension = Path(name).suffix.lower()
    # Аудио: проверяем контейнер/кодек через mutagen — тем же способом, что и
    # при загрузке. Так любой принятый на входе файл гарантированно можно
    # воспроизвести (раньше узкий список magic-байтов давал ученику 404).
    if extension in AUDIO_TYPES:
        return audio_content_matches(file, extension)
    expected = PREVIEW_SIGNATURES.get(extension)
    if not expected:
        return False
    position = file.tell()
    try:
        file.seek(0)
        header = file.read(16)
    finally:
        file.seek(position)
    return any(header.startswith(prefix) for prefix in expected)


def _file_response(file, *, inline, content_type):
    try:
        response = FileResponse(
            file.open("rb"),
            as_attachment=not inline,
            filename=Path(file.name).name,
            content_type=content_type,
        )
    except FileNotFoundError as exc:
        raise Http404 from exc
    response["Cache-Control"] = "private, no-store"
    response["X-Content-Type-Options"] = "nosniff"
    response["X-Frame-Options"] = "DENY"
    response["Referrer-Policy"] = "no-referrer"
    if inline:
        # Превью не исполняет ничего: ни скриптов, ни внешних ресурсов.
        response["Content-Security-Policy"] = (
            "default-src 'none'; img-src 'self'; media-src 'self'; style-src 'unsafe-inline'; sandbox"
        )
        response["Content-Disposition"] = f'inline; filename="{Path(file.name).name}"'
    return response


@login_required
@never_cache
def private_file(request, name):
    """Скачивание: только имена из БД, только с проверкой роли и принадлежности."""
    file = _resolve_private_file(request, name)
    if not file:
        raise Http404
    return _file_response(file, inline=False, content_type="application/octet-stream")


@login_required
@require_GET
@never_cache
def media_preview(request, name):
    """Inline-превью изображения или аудио. SVG, PDF и HTML не превьюируются никогда."""
    extension = Path(name).suffix.lower()
    content_type = PREVIEW_TYPES.get(extension)
    if not content_type:
        raise Http404
    file = _resolve_private_file(request, name)
    if not file:
        raise Http404
    try:
        if file.size > settings.LMS_MAX_FILE_BYTES:
            raise Http404
        with file.open("rb") as handle:
            if not _signature_matches(name, handle):
                raise Http404
    except FileNotFoundError as exc:
        raise Http404 from exc
    return _file_response(file, inline=True, content_type=content_type)


@require_GET
@never_cache
def health_live(request):
    return JsonResponse({"status": "ok"})


@require_GET
@never_cache
def health_ready(request):
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
        Submission.objects.exists()
        with tempfile.TemporaryFile(dir=settings.MEDIA_ROOT):
            pass
    except Exception:
        logger.exception("health.readiness_failed")
        return JsonResponse({"status": "unavailable"}, status=503)
    return JsonResponse({"status": "ok"})
