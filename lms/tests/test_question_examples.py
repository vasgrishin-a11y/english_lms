"""Образцы заполнения пунктов по типу и этапность формы задания.

Ключевая гарантия: каждый образец из ``QUESTION_EXAMPLES`` проходит ту же
валидацию, что и настоящий пункт, — учитель может стереть часть образца и
заполнить по аналогии, не сломав формат. Этапы (степпер) проверяются на
разметке формы: шесть шагов, необязательные помечены.
"""

from django.urls import reverse

from lms.forms import QUESTION_EXAMPLES, QuestionForm
from lms.models import Assignment, Question

from .base import LMSCase


class QuestionExamplesTests(LMSCase):
    def _make_quiz(self):
        return Assignment.objects.create(
            topic=self.topic,
            title="Quiz",
            description="d",
            assignment_type=Assignment.Type.QUIZ,
        )

    def test_every_kind_has_an_example(self):
        kinds = {value for value, _ in Question.Kind.choices}
        self.assertEqual(
            set(QUESTION_EXAMPLES),
            kinds,
            "У каждого типа пункта должен быть образец заполнения",
        )

    def test_examples_pass_question_validation(self):
        """Образец — это готовый корректный пункт: форма принимает его целиком."""
        for kind, example in QUESTION_EXAMPLES.items():
            with self.subTest(kind=kind):
                form = QuestionForm(
                    data={
                        "kind": kind,
                        "text": example["text"],
                        "choices_text": example["choices"],
                        "points": 1,
                        "order": 0,
                    }
                )
                self.assertTrue(form.is_valid(), form.errors)

    def test_examples_survive_save_and_choices_roundtrip(self):
        quiz = self._make_quiz()
        for kind, example in QUESTION_EXAMPLES.items():
            with self.subTest(kind=kind):
                form = QuestionForm(
                    data={
                        "kind": kind,
                        "text": example["text"],
                        "choices_text": example["choices"],
                        "points": 1,
                        "order": 0,
                    }
                )
                self.assertTrue(form.is_valid(), form.errors)
                question = form.save(commit=False)
                question.assignment = quiz
                question.save()
                form.save_choices(question)
                if kind in Question.MANUAL_KINDS:
                    self.assertFalse(question.choices.exists())
                else:
                    self.assertTrue(question.choices.exists())
                question.delete()


class QuestionExamplesPagesTests(LMSCase):
    def _make_quiz(self):
        return Assignment.objects.create(
            topic=self.topic,
            title="Quiz",
            description="d",
            assignment_type=Assignment.Type.QUIZ,
        )

    def test_questions_page_carries_examples(self):
        quiz = self._make_quiz()
        content = self.teacher_client.get(
            reverse("teacher_questions", args=[quiz.pk])
        ).content.decode()
        self.assertIn('id="question-examples"', content)
        self.assertIn("Match the words with their meanings", content)

    def test_question_form_page_carries_examples(self):
        quiz = self._make_quiz()
        question = Question.objects.create(assignment=quiz, kind=Question.Kind.MCQ, text="Q1")
        content = self.teacher_client.get(
            reverse("teacher_question_edit", args=[question.pk])
        ).content.decode()
        self.assertIn('id="question-examples"', content)
        self.assertIn("Choose the correct option", content)

    def test_quick_editor_fragment_carries_examples(self):
        quiz = self._make_quiz()
        response = self.teacher_client.get(
            reverse("teacher_assignment_quick_editor", args=[quiz.pk])
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn('id="question-examples"', response.content.decode())


class AssignmentFormStepsTests(LMSCase):
    """Этапность: степпер и якоря шагов присутствуют в полной форме."""

    def test_new_assignment_form_has_steps_bar(self):
        content = self.teacher_client.get(reverse("teacher_assignment_new")).content.decode()
        self.assertIn("data-steps", content)
        self.assertIn("data-steps-hint", content)
        self.assertIn('href="#step-type"', content)
        self.assertIn('href="#step-publish"', content)
        # Необязательные шаги помечены заранее
        self.assertIn('data-optional="1"', content)

    def test_all_step_anchors_exist_in_form(self):
        content = self.teacher_client.get(reverse("teacher_assignment_new")).content.decode()
        for anchor in (
            "step-type",
            "step-main",
            "step-audience",
            "step-params",
            "step-materials",
            "step-publish",
        ):
            with self.subTest(anchor=anchor):
                self.assertIn(f'id="{anchor}"', content)

    def test_steps_present_on_edit_page_too(self):
        content = self.teacher_client.get(
            reverse("teacher_assignment_form", args=[self.assignment.pk])
        ).content.decode()
        self.assertIn("data-steps", content)
        self.assertIn('id="step-main"', content)
