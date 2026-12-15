"""Bounded upload validation. Format checks are not a substitute for malware scanning."""

import codecs
import struct
from pathlib import Path
from zipfile import BadZipFile, ZipFile

import mutagen
from django.conf import settings
from django.core.exceptions import ValidationError

AUDIO_EXTENSIONS = {"mp3", "wav", "m4a", "ogg", "aac", "webm"}
#: Соответствие расширения аудио и классов mutagen. Единый источник правды для
#: проверки при загрузке (validate_upload) и при inline-превью (media_preview),
#: чтобы файл, принятый на входе, всегда можно было воспроизвести.
#: Для webm у mutagen нет своего парсера (Matroska/WebM — не тегируемые аудио),
#: поэтому там контейнер проверяется по EBML-магии (см. _looks_like_webm).
AUDIO_MUTAGEN_TYPES = {
    "mp3": {"MP3"},
    "wav": {"WAVE"},
    "m4a": {"MP4"},
    "aac": {"AAC"},
    "ogg": {"OggVorbis", "OggOpus", "OggSpeex", "OggFLAC"},
    "webm": set(),
}
#: Магические байты EBML — общего заголовка Matroska/WebM. Файлы, которые
#: браузерный MediaRecorder отдаёт как «audio/webm», начинаются именно так.
WEBM_MAGIC = b"\x1a\x45\xdf\xa3"


def _looks_like_webm(fileobj):
    """WebM-контейнер: EBML-магия плюс DocType «webm» в пределах заголовка."""
    position = fileobj.tell()
    try:
        fileobj.seek(0)
        header = fileobj.read(64)
    finally:
        fileobj.seek(position)
    return header.startswith(WEBM_MAGIC) and b"webm" in header


ALLOWED_FILE_EXTENSIONS = [
    "pdf",
    "doc",
    "docx",
    "txt",
    "rtf",
    "odt",
    "xls",
    "xlsx",
    "ppt",
    "pptx",
    "jpg",
    "jpeg",
    "png",
    "gif",
    "webp",
    "mp3",
    "wav",
    "m4a",
    "ogg",
    "aac",
    "webm",
    "zip",
    "rar",
    "7z",
]


def _bounded_zip_directory(file):
    # Check the EOCD before ZipFile allocates an object per central-directory
    # entry. A small compressed upload must not create an unbounded metadata list.
    file.seek(max(0, file.size - 65557))
    tail = file.read(65557)
    offset = tail.rfind(b"PK\x05\x06")
    if offset < 0 or offset + 22 > len(tail):
        return False
    _, disk, directory_disk, disk_entries, entries, directory_size, _, comment_size = struct.unpack(
        "<4s4H2LH", tail[offset : offset + 22]
    )
    file.seek(0)
    return (
        disk == directory_disk == 0
        and disk_entries == entries
        and entries <= 4096
        and directory_size <= 512 * 1024
        and offset + 22 + comment_size == len(tail)
    )


def validate_upload(file):
    if not file:
        return
    extension = Path(file.name).suffix.lower().lstrip(".")
    if extension not in ALLOWED_FILE_EXTENSIONS:
        raise ValidationError("Этот формат файла не разрешён.")
    try:
        if file.size > settings.LMS_MAX_FILE_BYTES:
            raise ValidationError(
                f"Максимальный размер файла: {settings.LMS_MAX_FILE_BYTES // (1024 * 1024)} MiB."
            )
        if file.size == 0:
            raise ValidationError("Пустой файл нельзя отправить.")
        file.open("rb")
        position = file.tell()
        try:
            file.seek(0)
            header = file.read(1024)
            file.seek(0)
            if extension in AUDIO_EXTENSIONS:
                if extension == "webm":
                    # У mutagen нет парсера WebM/Matroska: проверяем контейнер
                    # по EBML-магии и DocType. Длительность для webm недоступна,
                    # поэтому лимит записи в этом формате обеспечивает браузер.
                    valid = _looks_like_webm(file)
                else:
                    audio = mutagen.File(fileobj=file)
                    valid = (
                        audio is not None
                        and type(audio).__name__ in AUDIO_MUTAGEN_TYPES[extension]
                        and audio.info.length > 0
                    )
            elif extension == "txt":
                decoder = codecs.getincrementaldecoder("utf-8-sig")("strict")
                while chunk := file.read(64 * 1024):
                    if b"\x00" in chunk:
                        raise ValidationError(
                            "Текстовый файл должен быть в UTF-8 и не содержать бинарные данные."
                        )
                    decoder.decode(chunk)
                decoder.decode(b"", final=True)
                valid = True
            elif extension in {"zip", "docx", "xlsx", "pptx", "odt"}:
                if not _bounded_zip_directory(file):
                    raise ValidationError(
                        "Повреждённый архив или слишком большой каталог архива (ZIP64 не поддерживается)."
                    )
                with ZipFile(file) as archive:
                    names = set(archive.namelist())
                    markers = {
                        "docx": "word/document.xml",
                        "xlsx": "xl/workbook.xml",
                        "pptx": "ppt/presentation.xml",
                        "odt": "content.xml",
                    }
                    valid = bool(names) and (extension == "zip" or markers[extension] in names)
            elif extension in {"doc", "xls", "ppt"}:
                valid = header.startswith(b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1")
            else:
                signatures = {
                    "pdf": header.startswith(b"%PDF-"),
                    "rtf": header.lstrip().startswith(b"{\\rtf"),
                    "jpg": header.startswith(b"\xff\xd8\xff"),
                    "jpeg": header.startswith(b"\xff\xd8\xff"),
                    "png": header.startswith(b"\x89PNG\r\n\x1a\n"),
                    "gif": header.startswith((b"GIF87a", b"GIF89a")),
                    "webp": header.startswith(b"RIFF") and header[8:12] == b"WEBP",
                    "rar": header.startswith(b"Rar!\x1a\x07"),
                    "7z": header.startswith(b"7z\xbc\xaf\x27\x1c"),
                }
                valid = signatures.get(extension, False)
            if not valid:
                raise ValidationError(
                    "Содержимое файла не соответствует его формату или файл повреждён."
                )
        finally:
            file.seek(position)
    except (OSError, ValueError, EOFError, UnicodeError, BadZipFile, mutagen.MutagenError) as exc:
        raise ValidationError(
            "Не удалось прочитать файл. Загрузите неповреждённый файл правильного формата."
        ) from exc


def audio_content_matches(fileobj, extension):
    """Содержимое действительно является аудио заявленного расширения.

    Использует ту же проверку mutagen, что и ``validate_upload`` при приёме
    файла, поэтому любой корректно загруженный аудиофайл гарантированно
    проходит проверку при inline-превью (без хрупкого списка magic-байтов,
    который отбраковывал валидные MP3/контейнеры и отдавал ученику 404).
    """
    extension = extension.lower().lstrip(".")
    if extension == "webm":
        # Тот же критерий, что и при приёме файла в validate_upload.
        return _looks_like_webm(fileobj)
    expected = AUDIO_MUTAGEN_TYPES.get(extension)
    if not expected:
        return False
    position = fileobj.tell()
    try:
        fileobj.seek(0)
        audio = mutagen.File(fileobj=fileobj)
    except (OSError, ValueError, EOFError, mutagen.MutagenError):
        return False
    finally:
        fileobj.seek(position)
    return (
        audio is not None
        and type(audio).__name__ in expected
        and getattr(audio.info, "length", 0) > 0
    )


#: Запас на округление кодеков и задержку остановки записи в браузере.
RECORDING_TOLERANCE_SECONDS = 2


def audio_duration(file):
    """Длительность аудиофайла в секундах или None, если её не удалось прочитать."""
    if not file:
        return None
    try:
        file.open("rb")
        position = file.tell()
        try:
            file.seek(0)
            audio = mutagen.File(fileobj=file)
        finally:
            file.seek(position)
    except (OSError, ValueError, EOFError, mutagen.MutagenError):
        return None
    if audio is None or not getattr(audio, "info", None):
        return None
    return float(audio.info.length or 0)


def validate_recording_limit(file, limit_seconds):
    """Аудио длиннее лимита преподавателя отклоняется на сервере, а не только в браузере."""
    if not file or not limit_seconds:
        return
    if Path(file.name).suffix.lower().lstrip(".") not in AUDIO_EXTENSIONS:
        return
    duration = audio_duration(file)
    if duration is not None and duration > limit_seconds + RECORDING_TOLERANCE_SECONDS:
        from .models import format_duration

        raise ValidationError(
            f"Запись длиннее лимита: {format_duration(round(duration))} при лимите "
            f"{format_duration(limit_seconds)}. Сократите ответ и запишите заново."
        )


def validate_answer(assignment_type, text, file):
    errors = {}
    if assignment_type in {"text", "mixed"} and not text.strip():
        errors["text_answer"] = "Введите текстовый ответ."
    if assignment_type in {"file", "audio", "mixed"} and not file:
        errors["file_answer"] = "Загрузите файл. Нельзя удалить обязательный файл без замены."
    if assignment_type == "text" and file:
        errors["file_answer"] = "Для этого задания нужен только текстовый ответ."
    if (
        assignment_type == "audio"
        and file
        and Path(file.name).suffix.lower().lstrip(".") not in AUDIO_EXTENSIONS
    ):
        errors["file_answer"] = "Загрузите аудио: MP3, WAV, M4A, OGG, AAC или WEBM."
    if errors:
        raise ValidationError(errors)
