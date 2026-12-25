"""Библиотека контента преподавателя: шаблоны заданий, карточек и заготовки.

Здесь проверяются «продуктовые» гарантии (учитель видит заготовки в формах) и
инварианты контента: типы заданий и навыков соответствуют моделям, поля
заполнены. Раздел «Библиотека курсов» (готовые наборы с импортом одним
действием) удалён — регрессионные тесты ниже не дают ссылкам и маршрутам
вернуться незаметно.
"""

import re

from django.urls import reverse
from django.utils.html import escape

from lms.library import (
    ASSIGNMENT_PRESETS,
    BLOCK_SUGGESTIONS,
    TOPIC_SUGGESTIONS,
)
from lms.models import Assignment, Block, Skill

from .base import LMSCase


class LibraryRemovedTests(LMSCase):
    """Раздел «Библиотека курсов» выведен из продукта: маршрута и ссылок нет."""

    def test_library_route_is_gone(self):
        response = self.teacher_client.get(reverse("teacher_curriculum") + "library/")
        # Прежний адрес /teacher/library/ больше не обслуживается.
        self.assertEqual(response.status_code, 404)

    def test_curriculum_page_has_no_library_link(self):
        content = self.teacher_client.get(reverse("teacher_curriculum")).content.decode()
        self.assertNotIn("teacher/library", content)
        self.assertNotIn("Взять готовый курс", content)


class LibraryContentTests(LMSCase):
    """Статические проверки контента: дешевле поймать опечатку здесь, чем в проде."""

    def test_presets_match_model_choices(self):
        types = {value for value, _ in Assignment.Type.choices}
        ids = set()
        for preset in ASSIGNMENT_PRESETS:
            with self.subTest(preset=preset["id"]):
                self.assertNotIn(preset["id"], ids)
                ids.add(preset["id"])
                fields = preset["fields"]
                self.assertIn(fields["assignment_type"], types)
                self.assertTrue(fields["title"].strip())
                self.assertTrue(fields["description"].strip())
                self.assertGreaterEqual(fields["max_points"], 1)
                self.assertLessEqual(fields["max_points"], 1000)

    def test_presets_reference_known_skills(self):
        known = {value for value, _ in Skill.Kind.choices}
        for preset in ASSIGNMENT_PRESETS:
            for skill in preset["skills"]:
                self.assertIn(skill, known)

    def test_block_and_topic_suggestions_are_filled(self):
        self.assertGreaterEqual(len(BLOCK_SUGGESTIONS), 5)
        self.assertGreaterEqual(len(TOPIC_SUGGESTIONS), 10)
        levels = {value for value, _ in Block._meta.get_field("cefr_level").choices}
        for suggestion in BLOCK_SUGGESTIONS:
            with self.subTest(block=suggestion["name"]):
                self.assertTrue(suggestion["description"].strip())
                if suggestion["cefr_level"]:
                    self.assertIn(suggestion["cefr_level"], levels)
        for suggestion in TOPIC_SUGGESTIONS:
            with self.subTest(topic=suggestion["title"]):
                self.assertTrue(suggestion["description"].strip())


class FormPresetsTests(LMSCase):
    def test_assignment_form_offers_presets(self):
        response = self.teacher_client.get(reverse("teacher_assignment_new"))
        content = response.content.decode()
        self.assertIn("Быстрые шаблоны заданий", content)
        self.assertIn('id="assignment-presets"', content)
        for preset in ASSIGNMENT_PRESETS:
            with self.subTest(preset=preset["id"]):
                # Метки содержат «&» — в HTML они экранируются.
                self.assertIn(escape(preset["label"]), content)
                self.assertIn(f'data-preset="{preset["id"]}"', content)

    def test_assignment_form_tags_presets_by_type(self):
        """Каждая карточка шаблона помечена своим типом задания.

        По ``data-preset-type`` JS оставляет видимыми только шаблоны
        выбранного типа, остальные скрывает и отключает.
        """
        content = self.teacher_client.get(reverse("teacher_assignment_new")).content.decode()
        tagged = dict(re.findall(r'data-preset="([^"]+)" data-preset-type="([^"]+)"', content))
        expected = {
            preset["id"]: preset["fields"]["assignment_type"] for preset in ASSIGNMENT_PRESETS
        }
        self.assertEqual(tagged, expected)

    def test_assignment_form_has_preset_type_filter_ui(self):
        """Подсказка фильтра и пустое состояние для типов без шаблонов."""
        content = self.teacher_client.get(reverse("teacher_assignment_new")).content.decode()
        self.assertIn("data-preset-filter-hint", content)
        self.assertIn("data-preset-empty", content)
        self.assertIn("Для выбранного типа быстрых шаблонов пока нет", content)
        self.assertIn("data-preset-group-heading", content)
        self.assertIn("data-preset-type-group", content)

    def test_preset_filter_js_disables_mismatched_templates(self):
        """JS: несовпадающие шаблоны скрыты, отключены и не применяются."""
        from pathlib import Path

        from django.contrib.staticfiles import finders

        js = Path(finders.find("lms/js/lms.js")).read_text(encoding="utf-8")
        self.assertIn("function syncPresets", js)
        self.assertIn("[data-preset][data-preset-type]", js)
        self.assertIn("button.disabled = !matches", js)
        self.assertIn("button.hidden = !matches", js)
        self.assertIn('classList.toggle("is-incompatible"', js)
        self.assertIn("data-preset-empty", js)
        self.assertIn("syncPresets(selectedType())", js)
        # Guard в обработчике клика: шаблон другого типа не применяется.
        self.assertIn("if (button.disabled) return;", js)
        self.assertIn("currentType !== presetType", js)

    def test_assignment_form_shows_expected_vs_submitted(self):
        self.submit()
        response = self.teacher_client.get(
            reverse("teacher_assignment_form", args=[self.assignment.pk])
        )
        content = response.content.decode()
        self.assertIn("Кто сдал это задание", content)
        # Сдал только self.student, второй ученик (self.other) — в списке должников.
        self.assertIn("Ещё не сдали", content)
        self.assertIn("other", content)

    def test_new_assignment_form_has_no_progress_panel(self):
        content = self.teacher_client.get(reverse("teacher_assignment_new")).content.decode()
        self.assertNotIn("Кто сдал это задание", content)

    def test_block_and_topic_forms_offer_suggestions(self):
        block_page = self.teacher_client.get(reverse("teacher_block_new")).content.decode()
        self.assertIn("Готовые варианты классов", block_page)
        self.assertIn('id="block-suggestions"', block_page)
        self.assertIn(BLOCK_SUGGESTIONS[0]["name"], block_page)

        topic_page = self.teacher_client.get(reverse("teacher_topic_new")).content.decode()
        self.assertIn("Готовые темы по английскому", topic_page)
        self.assertIn('id="topic-suggestions"', topic_page)
        self.assertIn(TOPIC_SUGGESTIONS[0]["title"], topic_page)

    def test_assignment_form_still_saves(self):
        response = self.teacher_client.post(
            reverse("teacher_assignment_new"),
            {
                "topic": self.topic.pk,
                "title": "Preset based task",
                "description": "Write 100 words about your weekend.",
                "assignment_type": Assignment.Type.TEXT,
                "max_points": 20,
                "status": Assignment.Publication.DRAFT,
                "order": 0,
                "is_active": "on",
            },
        )
        self.assertRedirects(response, reverse("teacher_curriculum"))
        self.assertTrue(Assignment.objects.filter(title="Preset based task").exists())
