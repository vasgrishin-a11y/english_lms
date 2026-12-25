"""Библиотека готового контента преподавателя английского.

Заготовки, которые подставляются в формы учителя:

* ``ASSIGNMENT_PRESETS`` — шаблоны заданий (форма «Новое задание»);
* ``BLOCK_SUGGESTIONS`` / ``TOPIC_SUGGESTIONS`` — готовые формулировки блоков
  и тем, подставляются в соответствующие формы;
* ``CARD_PRESETS`` — шаблоны наборов карточек по темам и уровням CEFR
  (страница карточек задания-тренажёра).

Раздел «Библиотека курсов» (готовые наборы COURSE_PACKS с импортом одним
действием) удалён: им не пользовались. История — в git, восстановить можно
коммитом до ``remove-library``.

Контент живёт в коде, а не в базе: его можно читать в ревью, версионировать и
переиспользовать в новых развёртываниях.
"""

from .levels import group_items
from .models import Choice, Flashcard, Question

# ── Шаблоны заданий ────────────────────────────────────────────────────────
# Подставляются в форму «Новое задание» целиком: заголовок, условия, тип сдачи
# и разумный максимум баллов. ``skills`` — слаги навыков для автоотметки.
ASSIGNMENT_PRESETS = [
    {
        "id": "gap-fill",
        "icon": "pencil",
        "label": "Fill in the Blanks",
        "tagline": "Грамматика: пропуски с маркерами времени",
        "level": "A2",
        "fields": {
            "title": "Fill in the Blanks: Present Perfect vs Past Simple",
            "description": (
                "Complete the sentences with the verb in brackets in the correct "
                "tense (Present Perfect or Past Simple).\n\n"
                "1. I ___ (already / finish) my homework, so I can go out now.\n"
                "2. We ___ (visit) the British Museum last summer.\n"
                "3. She ___ (live) in London since 2019.\n"
                "4. They ___ (not / see) each other for three years.\n"
                "5. ___ you ever ___ (try) haggis?\n\n"
                "Pay attention to time markers: already, yet, since, for, "
                "last summer, three years ago.\n\n"
                "Marking: 1 point per sentence. Write the full verb form, "
                "not only the auxiliary."
            ),
            "assignment_type": "text",
            "max_points": 20,
        },
        "skills": ["grammar"],
    },
    {
        "id": "cloze-text",
        "icon": "file-text",
        "label": "Text with Gaps",
        "tagline": "Текст с пропусками: ответы прямо в тексте",
        "level": "A2",
        "fields": {
            "title": "Text with Gaps: A Day in the Countryside",
            "description": (
                "Read the text and complete each gap with ONE word or the form "
                "in brackets. Write your answers directly in the text.\n\n"
                "Last Saturday my family and I [[1]] (decide) to spend the day in "
                "the countryside. We ___ (leave) home early because we wanted to "
                "avoid the traffic. When we arrived, the sun [[3]] (shine) and the "
                "birds were singing. My little brother ___ (run) straight to the "
                "river, but Dad [[5]] (stop) him just in time.\n\n"
                "Marking: 1 point per gap. Spelling counts, but capital letters "
                "and punctuation do not."
            ),
            "assignment_type": "text",
            "max_points": 5,
        },
        "skills": ["grammar", "reading"],
    },
    {
        "id": "transformation",
        "icon": "refresh",
        "label": "Key Word Transformation",
        "tagline": "B1–B2: перефразирование с ключевым словом",
        "level": "B1",
        "fields": {
            "title": "Key Word Transformations (2–5 words)",
            "description": (
                "Complete the second sentence so that it means the same as the "
                "first. Use the key word in CAPITALS. Do not change the key word. "
                "Use between TWO and FIVE words including the key word.\n\n"
                "1. I'm sure it wasn't Maria who called you.\n"
                "   It ___ ___ ___ ___ ___ (CAN'T)\n"
                "2. 'Where do you live?' she asked me.\n"
                "   She asked me where ___ ___ ___ (I)\n"
                "3. They started learning English five years ago.\n"
                "   They ___ ___ ___ for five years (BEEN)\n"
                "4. The film was so boring that we left the cinema.\n"
                "   The film was ___ ___ ___ we left the cinema (SUCH)\n\n"
                "Marking: 2 points per item, all or nothing. Spelling counts."
            ),
            "assignment_type": "text",
            "max_points": 20,
        },
        "skills": ["grammar", "vocabulary"],
    },
    {
        "id": "error-correction",
        "icon": "search",
        "label": "Find & Correct Mistakes",
        "tagline": "Поиск ошибки + объяснение правила",
        "level": "B1",
        "fields": {
            "title": "Find and Correct the Mistakes",
            "description": (
                "Each sentence contains ONE mistake. Rewrite the sentence "
                "correctly and explain the rule in one line (in Russian or "
                "English).\n\n"
                "1. She don't like getting up early.\n"
                "2. I have visited Paris last month.\n"
                "3. He is married with a doctor.\n"
                "4. We enjoyed a lot at the party.\n"
                "5. If I will have time, I'll call you.\n\n"
                "Marking: 2 points per sentence — 1 for the correct sentence, "
                "1 for the explanation. Do not rewrite the sentences that are "
                "already correct; mark them with a tick."
            ),
            "assignment_type": "text",
            "max_points": 20,
        },
        "skills": ["grammar"],
    },
    {
        "id": "essay-rubric",
        "icon": "file-text",
        "label": "Essay with Rubric",
        "tagline": "Мнение + шкала из 4 критериев",
        "level": "B2",
        "fields": {
            "title": "Opinion Essay: Should schools ban mobile phones?",
            "description": (
                "Write an opinion essay of 200–250 words.\n\n"
                "Structure: introduction with a clear thesis → 2 body "
                "paragraphs with arguments and examples → a counter-argument "
                "and your response → conclusion.\n\n"
                "Use at least 5 linking words (however, therefore, moreover, "
                "on the other hand, as a result) and avoid repeating the same "
                "opinion verb.\n\n"
                "Marking (5 points per criterion, 20 total):\n"
                "• Task Achievement — position is clear and developed;\n"
                "• Coherence & Cohesion — logical paragraphs and linking;\n"
                "• Lexical Resource — range and accuracy of vocabulary;\n"
                "• Grammatical Range & Accuracy — variety of structures."
            ),
            "assignment_type": "text",
            "max_points": 20,
        },
        "skills": ["writing"],
    },
    {
        "id": "listening",
        "icon": "headphones",
        "label": "Listening & Dictation",
        "tagline": "Аудирование + пословный диктант",
        "level": "A2",
        "fields": {
            "title": "Listening: comprehension + dictation",
            "description": (
                "Part 1 — Comprehension. Listen to the recording (attached) "
                "twice and answer the questions in full sentences:\n"
                "1. Where does the speaker usually work from?\n"
                "2. What are two advantages of this arrangement?\n"
                "3. What problem does the speaker mention?\n\n"
                "Part 2 — Dictation. Listen to the final paragraph and write it "
                "down word for word. You may listen up to four times. Punctuation "
                "and capital letters count.\n\n"
                "Marking: 10 points for comprehension (3 + 4 + 3), 10 points for "
                "the dictation (0.5 per correct word)."
            ),
            "assignment_type": "mixed",
            "max_points": 20,
        },
        "skills": ["listening", "writing"],
    },
    {
        "id": "speaking",
        "icon": "mic",
        "label": "Speaking Response",
        "tagline": "Устный ответ 1.5–2 минуты",
        "level": "B1",
        "fields": {
            "title": "Speaking: describe a memorable trip (1.5–2 min)",
            "description": (
                "Record a 1.5–2 minute answer and upload the audio file.\n\n"
                "Cover the following:\n"
                "• where you went and who with;\n"
                "• what you did there (use at least two past tenses);\n"
                "• why you remember this trip;\n"
                "• whether you would like to go back and why.\n\n"
                "Tips: signpost your answer (First of all…, What I remember "
                "most is…, On the whole…), pause between ideas instead of "
                "filling the gaps with 'eee'.\n\n"
                "Marking: Fluency 5, Vocabulary 5, Grammar 5, Pronunciation 5."
            ),
            "assignment_type": "audio",
            "max_points": 20,
        },
        "skills": ["speaking"],
    },
    {
        "id": "reading",
        "icon": "book",
        "label": "Reading Comprehension",
        "tagline": "Текст + вопросы True/False/Not Stated",
        "level": "B1",
        "fields": {
            "title": "Reading: True / False / Not Stated",
            "description": (
                "Read the text (attached or pasted below) and mark each "
                "statement as True, False or Not Stated. Justify every False "
                "answer with a quote from the text.\n\n"
                "1. …\n2. …\n3. …\n4. …\n5. …\n6. …\n\n"
                "Then answer in 3–4 sentences: what is the author's attitude "
                "to the problem and which sentence shows it best?\n\n"
                "Marking: 1 point per statement, 4 points for the attitude "
                "answer. A justification is required for 'False'."
            ),
            "assignment_type": "text",
            "max_points": 20,
        },
        "skills": ["reading"],
    },
    {
        "id": "vocabulary",
        "icon": "cards",
        "label": "Vocabulary Set",
        "tagline": "Словообразование и коллокации + карточки",
        "level": "A2",
        "fields": {
            "title": "Vocabulary: word formation and collocations",
            "description": (
                "Part 1 — Word formation. Complete the table with the missing "
                "word forms (noun / verb / adjective / adverb):\n"
                "decide · ___ · ___ · ___\n"
                "___ · to succeed · ___ · ___\n"
                "employ · ___ · ___ · ___\n\n"
                "Part 2 — Collocations. Choose the correct verb: "
                "(do / make) a decision, (do / make) progress, "
                "(take / give) responsibility, (pay / give) attention.\n\n"
                "Part 3 — Use each new word in your own sentence about your "
                "studies.\n\n"
                "Marking: 12 points for the table, 4 for collocations, "
                "4 for your sentences. Repeat the set in the trainer "
                "(flashcards) before submitting."
            ),
            "assignment_type": "text",
            "max_points": 20,
        },
        "skills": ["vocabulary"],
    },
    {
        "id": "quiz",
        "icon": "target",
        "label": "Автопроверяемый тест",
        "tagline": "10 вопросов: выбор, пропуск, соответствие",
        "level": "A2",
        "fields": {
            "title": "Grammar & Vocabulary Quiz (auto-checked)",
            "description": (
                "Ten questions, one attempt is checked automatically.\n"
                "Types: multiple choice, gap fill (one word), matching.\n"
                "You can see your result immediately after submitting.\n\n"
                "Tip for the teacher: add questions on the next screen — "
                "the maximum score is calculated from the question points "
                "automatically."
            ),
            "assignment_type": "quiz",
            "max_points": 10,
        },
        "skills": ["grammar", "vocabulary"],
    },
    {
        "id": "order",
        "icon": "list-ordered",
        "label": "Sentence Builder",
        "tagline": "Соберите предложение из слов — автопроверка порядка",
        "level": "A1",
        "fields": {
            "title": "Sentence Builder: put the words in the correct order",
            "description": (
                "Put the words in the correct order to make a sentence. "
                "Click the words or drag them to build the sentence.\n\n"
                "1. never / I / have / to / been / London\n"
                "2. if / you / study / you / hard / will / pass / the exam\n"
                "3. was / while / I / cooking / he / called\n\n"
                "Marking: automatic — 1 point if the whole sentence is in the right order, "
                "partial credit for words in the correct position."
            ),
            "assignment_type": "quiz",
            "max_points": 10,
        },
        "skills": ["grammar"],
    },
    {
        "id": "sort",
        "icon": "columns",
        "label": "Sort into Columns",
        "tagline": "Распределите слова по колонкам — автопроверка",
        "level": "A1",
        "fields": {
            "title": "Sort the words: countable / uncountable / both",
            "description": (
                "Drag each word into the correct column. "
                "Sorting exercise: term → column.\n\n"
                "Columns: Countable, Uncountable, Both\n"
                "Words: advice, chair, information, apple, money, child, furniture, job\n\n"
                "Marking: automatic — 1 point per correctly placed word."
            ),
            "assignment_type": "quiz",
            "max_points": 10,
        },
        "skills": ["vocabulary", "grammar"],
    },
    {
        "id": "spell",
        "icon": "shuffle",
        "label": "Word from Letters",
        "tagline": "Анаграмма: соберите слово из букв",
        "level": "A1",
        "fields": {
            "title": "Anagram: make a word from the letters",
            "description": (
                "Make a word from the given letters. Click the tiles or type the word.\n\n"
                "Example: letters 'b o o k' → 'book'. "
                "Accepts several variants (e.g. colour/color).\n\n"
                "Marking: automatic, case-insensitive, ignores punctuation."
            ),
            "assignment_type": "quiz",
            "max_points": 10,
        },
        "skills": ["vocabulary"],
    },
    {
        "id": "project",
        "icon": "layers",
        "label": "Mini-project",
        "tagline": "Групповой проект + презентация",
        "level": "B1",
        "fields": {
            "title": "Mini-project: present your idea in 3 slides",
            "description": (
                "In pairs or individually, prepare a 3-slide presentation "
                "(attach the file) and a 150-word summary in the text field.\n\n"
                "Slide 1 — the problem and why it matters;\n"
                "Slide 2 — your solution with one concrete example;\n"
                "Slide 3 — what you need to start (resources, time, people).\n\n"
                "Speak for 2–3 minutes if you record the presentation.\n\n"
                "Marking: Content and structure 10, Language accuracy 10, "
                "Design and clarity 5, Delivery 5."
            ),
            "assignment_type": "mixed",
            "max_points": 30,
        },
        "skills": ["speaking", "writing"],
    },
    {
        "id": "email",
        "icon": "send",
        "label": "Practical Email",
        "tagline": "B1: письмо с регистром и связками",
        "level": "B1",
        "fields": {
            "title": "Practical email: change an appointment",
            "description": (
                "Write a polite email of 120–150 words to a language school. "
                "You need to change your lesson time, explain why, suggest two "
                "alternative times and ask about the cancellation policy.\n\n"
                "Use a subject line, an appropriate greeting and closing. Include "
                "at least three polite phrases: I would be grateful if…, Would it "
                "be possible…, I apologise for…\n\n"
                "Marking: task completion 5, organisation 5, vocabulary 5, grammar 5."
            ),
            "assignment_type": "text",
            "max_points": 20,
        },
        "skills": ["writing", "vocabulary"],
    },
    {
        "id": "translation",
        "icon": "language",
        "label": "Translation in Context",
        "tagline": "Перевод + объяснение выбора конструкции",
        "level": "B2",
        "fields": {
            "title": "Translation: everyday phrases in context",
            "description": (
                "Translate the eight sentences into natural English. Do not use "
                "a word-for-word translation. Then choose two sentences and "
                "explain why you selected the tense or modal verb.\n\n"
                "1. Я уже отправил письмо.\n2. Мы встречаемся в шесть?\n"
                "3. Если будет дождь, мы останемся дома.\n4. Она должна была позвонить.\n\n"
                "Marking: 1 point for each accurate sentence and 2 points for each explanation."
            ),
            "assignment_type": "text",
            "max_points": 20,
        },
        "skills": ["grammar", "writing"],
    },
    {
        "id": "role-play",
        "icon": "mic",
        "label": "Role-play Dialogue",
        "tagline": "Ролевая ситуация: говорение и реакция",
        "level": "A2",
        "fields": {
            "title": "Role-play: solve a problem at a hotel",
            "description": (
                "Record a 2-minute dialogue or submit a written script. You are "
                "a guest whose room has two problems. Explain the situation, stay "
                "polite, ask for a solution and react to the receptionist's offer.\n\n"
                "Use at least four phrases for polite complaints and two follow-up "
                "questions. Mark the moments where you would pause or stress a word.\n\n"
                "Marking: interaction 5, fluency 5, vocabulary 5, accuracy 5."
            ),
            "assignment_type": "mixed",
            "max_points": 20,
        },
        "skills": ["speaking", "listening"],
    },
    {
        "id": "collocations",
        "icon": "cards",
        "label": "Collocations Sprint",
        "tagline": "Лексические сочетания + личные примеры",
        "level": "B2",
        "fields": {
            "title": "Collocations: make, do, take or get",
            "description": (
                "Complete the collocations and use each one in a sentence about "
                "your week: make a decision, do research, take responsibility, "
                "get feedback, make an effort, do a favour, take a break, get "
                "permission. Add a Russian translation for four expressions.\n\n"
                "Marking: 1 point per collocation, 1 per natural example, 4 for translations."
            ),
            "assignment_type": "text",
            "max_points": 20,
        },
        "skills": ["vocabulary"],
    },
    {
        "id": "picture-story",
        "icon": "image",
        "label": "Picture Story",
        "tagline": "A2–B1: последовательный рассказ по картинкам",
        "level": "A2",
        "fields": {
            "title": "Picture story: an unexpected morning",
            "description": (
                "Look at the four pictures attached and tell the story in 120–160 "
                "words. Use Past Simple for the main events and Past Continuous "
                "for the background. Add a title and one sentence describing the "
                "character's feelings.\n\n"
                "Marking: sequence 5, tense contrast 5, vocabulary 5, clarity 5."
            ),
            "assignment_type": "mixed",
            "max_points": 20,
        },
        "skills": ["writing", "grammar"],
    },
    {
        "id": "reflection",
        "icon": "quote",
        "label": "Learning Reflection",
        "tagline": "Метакогнитивное задание с языковой целью",
        "level": "B1",
        "fields": {
            "title": "Learning reflection: my next English goal",
            "description": (
                "Write 100–120 words about one English skill you improved this "
                "month. Give one specific example, name one difficulty and set a "
                "SMART goal for the next two weeks. Use at least three linking "
                "words and one sentence with although.\n\n"
                "Marking: reflection 5, examples 5, language 5, goal quality 5."
            ),
            "assignment_type": "text",
            "max_points": 20,
        },
        "skills": ["writing"],
    },
]

# ── Шаблоны наборов карточек по уровням ────────────────────────────────────
# Квизлет в интерфейсе — задание тренажёрного типа: преподаватель выбирает
# шаблон по теме и уровню, правит название/описание и получает готовые карточки.
# ``topic`` — ключ группировки, ``level`` — CEFR-уровень набора.
CARD_LEVELS = ["A1", "A2", "B1", "B2", "C1"]

CARD_PRESETS = [
    {
        "id": "everyday-a1",
        "icon": "home",
        "label": "Everyday Words · A1",
        "tagline": "10 базовых слов: дом, семья, день",
        "topic": "everyday",
        "topic_label": "Повседневное",
        "level": "A1",
        "fields": {
            "title": "Everyday Words · A1",
            "description": "Первый десяток слов для тренажёра: дом, семья и распорядок дня.",
        },
        "cards": [
            {"front": "family", "back": "семья", "example": "My family is big."},
            {"front": "home", "back": "дом", "example": "I am at home."},
            {"front": "morning", "back": "утро", "example": "Good morning!"},
            {"front": "water", "back": "вода", "example": "A glass of water, please."},
            {"front": "food", "back": "еда", "example": "I like this food."},
            {"front": "friend", "back": "друг", "example": "She is my friend."},
            {"front": "school", "back": "школа", "example": "We go to school."},
            {"front": "day", "back": "день", "example": "Have a nice day!"},
            {"front": "night", "back": "ночь", "example": "Good night!"},
            {"front": "happy", "back": "счастливый", "example": "I am happy today."},
        ],
    },
    {
        "id": "food-a1",
        "icon": "star",
        "label": "Food & Shopping · A1",
        "tagline": "Еда, покупки и кафе",
        "topic": "food",
        "topic_label": "Еда",
        "level": "A1",
        "fields": {
            "title": "Food & Shopping · A1",
            "description": "Базовая лексика покупок и еды с короткими примерами.",
        },
        "cards": [
            {"front": "bread", "back": "хлеб", "example": "Fresh bread."},
            {"front": "milk", "back": "молоко", "example": "A bottle of milk."},
            {"front": "apple", "back": "яблоко", "example": "A red apple."},
            {"front": "to buy", "back": "покупать", "example": "I buy bread every day."},
            {"front": "price", "back": "цена", "example": "What is the price?"},
            {"front": "shop", "back": "магазин", "example": "The shop is open."},
            {"front": "to pay", "back": "платить", "example": "Can I pay by card?"},
            {"front": "receipt", "back": "чек", "example": "Here is your receipt."},
        ],
    },
    {
        "id": "kids-a1",
        "icon": "star",
        "label": "Kids First Words · A1",
        "tagline": "Цвета, животные, игрушки",
        "topic": "kids",
        "topic_label": "Детям",
        "level": "A1",
        "fields": {
            "title": "Kids · My first words",
            "description": "Игровые слова первого месяца: цвета, животные и игрушки.",
        },
        "cards": [
            {"front": "red", "back": "красный", "example": "A red ball."},
            {"front": "blue", "back": "синий", "example": "A blue toy."},
            {"front": "cat", "back": "кот", "example": "The cat is funny."},
            {"front": "dog", "back": "собака", "example": "My dog can run."},
            {"front": "toy", "back": "игрушка", "example": "My toy is new."},
            {"front": "ball", "back": "мяч", "example": "Catch the ball!"},
            {"front": "sun", "back": "солнце", "example": "The sun is yellow."},
            {"front": "star", "back": "звезда", "example": "I see a star."},
        ],
    },
    {
        "id": "travel-a2",
        "icon": "compass",
        "label": "Travel Essentials · A2",
        "tagline": "Аэропорт, отель, транспорт",
        "topic": "travel",
        "topic_label": "Путешествия",
        "level": "A2",
        "fields": {
            "title": "Travel and Transport · A2",
            "description": "10 слов и выражений по теме «путешествия» для тренажёра.",
        },
        "cards": [
            {
                "front": "departure",
                "back": "отправление, вылет",
                "example": "Our departure time is 7 a.m.",
            },
            {
                "front": "to check in",
                "back": "регистрироваться (на рейс)",
                "example": "We checked in online.",
            },
            {
                "front": "boarding pass",
                "back": "посадочный талон",
                "example": "Show your boarding pass at the gate.",
            },
            {"front": "luggage", "back": "багаж", "example": "How many pieces of luggage?"},
            {
                "front": "to book",
                "back": "бронировать",
                "example": "I booked a hotel near the beach.",
            },
            {
                "front": "return ticket",
                "back": "билет туда-обратно",
                "example": "A return ticket is cheaper.",
            },
            {
                "front": "delay",
                "back": "задержка",
                "example": "The flight was delayed by two hours.",
            },
            {
                "front": "sightseeing",
                "back": "осмотр достопримечательностей",
                "example": "We went sightseeing in Rome.",
            },
            {"front": "journey", "back": "поездка", "example": "The journey took five hours."},
            {
                "front": "harbour",
                "back": "гавань, порт",
                "example": "The old harbour is beautiful.",
            },
        ],
    },
    {
        "id": "hotel-a2",
        "icon": "home",
        "label": "At the Hotel · A2",
        "tagline": "Заселение, удобства, жалобы",
        "topic": "travel",
        "topic_label": "Путешествия",
        "level": "A2",
        "fields": {
            "title": "Hotel · Vocabulary A2",
            "description": "Лексика отеля: заселение, удобства и вежливые жалобы.",
        },
        "cards": [
            {
                "front": "check-in",
                "back": "регистрация, заселение",
                "example": "Check-in is at 2 p.m.",
            },
            {"front": "reception", "back": "ресепшн, стойка", "example": "Ask at the reception."},
            {"front": "facilities", "back": "удобства", "example": "The facilities are excellent."},
            {
                "front": "to complain",
                "back": "жаловаться",
                "example": "We complained about the noise.",
            },
            {
                "front": "to upgrade",
                "back": "повысить класс номера",
                "example": "They upgraded us to a suite.",
            },
            {"front": "bill", "back": "счёт", "example": "Could I have the bill, please?"},
            {
                "front": "single room",
                "back": "одноместный номер",
                "example": "I booked a single room.",
            },
            {"front": "key card", "back": "ключ-карта", "example": "Here is your key card."},
        ],
    },
    {
        "id": "exam-a2",
        "exams": ["oge"],
        "icon": "target",
        "label": "Exam Words · A2 (ОГЭ)",
        "tagline": "Школа, учёба, экзамены",
        "topic": "exams",
        "topic_label": "Экзамены",
        "level": "A2",
        "fields": {
            "title": "Exam Words · A2",
            "description": "Лексика школьных экзаменов: задания, письмо, говорение.",
        },
        "cards": [
            {"front": "task", "back": "задание", "example": "Read the task carefully."},
            {"front": "answer", "back": "ответ", "example": "Write your answer here."},
            {"front": "mistake", "back": "ошибка", "example": "Find the mistake."},
            {
                "front": "to pass an exam",
                "back": "сдать экзамен",
                "example": "She passed the exam.",
            },
            {"front": "to fail", "back": "провалить", "example": "Don't be afraid to fail."},
            {"front": "mark", "back": "оценка", "example": "He got a good mark."},
            {"front": "essay", "back": "эссе, сочинение", "example": "Write an essay."},
            {
                "front": "to revise",
                "back": "повторять (материал)",
                "example": "Revise the words daily.",
            },
        ],
    },
    {
        "id": "phrasal-b1",
        "icon": "refresh",
        "label": "Phrasal Verbs · B1",
        "tagline": "Работа и учёба: 10 глаголов",
        "topic": "verbs",
        "topic_label": "Глаголы",
        "level": "B1",
        "fields": {
            "title": "Phrasal verbs · Work and Study",
            "description": "Фразовые глаголы для работы и учёбы с примерами.",
        },
        "cards": [
            {
                "front": "to carry out",
                "back": "проводить, выполнять",
                "example": "We carried out a survey.",
            },
            {
                "front": "to put off",
                "back": "откладывать",
                "example": "Don't put off your homework.",
            },
            {"front": "to look into", "back": "изучать", "example": "I'll look into this problem."},
            {
                "front": "to come up with",
                "back": "придумать",
                "example": "She came up with a great idea.",
            },
            {
                "front": "to hand in",
                "back": "сдавать (работу)",
                "example": "Hand in your essays by Friday.",
            },
            {
                "front": "to catch up on",
                "back": "наверстать",
                "example": "I need to catch up on sleep.",
            },
            {"front": "to take on", "back": "брать на себя", "example": "He took on extra work."},
            {
                "front": "to fall behind",
                "back": "отставать",
                "example": "Don't fall behind the schedule.",
            },
            {"front": "to find out", "back": "выяснять", "example": "I found out the truth."},
            {
                "front": "to run out of",
                "back": "исчерпать (запас)",
                "example": "We ran out of time.",
            },
        ],
    },
    {
        "id": "business-b1",
        "icon": "send",
        "label": "Business Basics · B1",
        "tagline": "Финансы и маркетинг",
        "topic": "business",
        "topic_label": "Бизнес",
        "level": "B1",
        "fields": {
            "title": "Finance and Marketing · B1",
            "description": "Базовые термины финансов и маркетинга.",
        },
        "cards": [
            {"front": "revenue", "back": "выручка", "example": "Revenue grew by 12%."},
            {"front": "profit", "back": "прибыль", "example": "The profit doubled."},
            {"front": "budget", "back": "бюджет", "example": "The budget was cut."},
            {
                "front": "target audience",
                "back": "целевая аудитория",
                "example": "Our target audience is 25–35.",
            },
            {"front": "to launch", "back": "запускать", "example": "We launched the app in March."},
            {"front": "invoice", "back": "счёт-фактура", "example": "Pay the invoice in 30 days."},
            {
                "front": "meeting",
                "back": "встреча, совещание",
                "example": "The meeting starts at 10.",
            },
            {"front": "deadline", "back": "дедлайн", "example": "We missed the deadline."},
            {
                "front": "feedback",
                "back": "обратная связь",
                "example": "Customer feedback was positive.",
            },
            {
                "front": "stakeholder",
                "back": "заинтересованная сторона",
                "example": "We informed all stakeholders.",
            },
        ],
    },
    {
        "id": "movie-b1",
        "icon": "play",
        "label": "Movie Time · B1",
        "tagline": "Жанры, сюжет, рецензия",
        "topic": "movies",
        "topic_label": "Кино",
        "level": "B1",
        "fields": {
            "title": "Movie Time · Vocabulary",
            "description": "Жанры и слова для обсуждения фильмов.",
        },
        "cards": [
            {"front": "plot", "back": "сюжет", "example": "The plot was predictable."},
            {"front": "genre", "back": "жанр", "example": "My favourite genre is comedy."},
            {"front": "review", "back": "рецензия", "example": "I read a review first."},
            {"front": "starring", "back": "в главных ролях", "example": "Starring Tom Hanks."},
            {"front": "soundtrack", "back": "саундтрек", "example": "The soundtrack is amazing."},
            {"front": "gripping", "back": "захватывающий", "example": "A gripping thriller."},
            {"front": "boring", "back": "скучный", "example": "The second half was boring."},
            {"front": "to recommend", "back": "рекомендовать", "example": "I recommend this film."},
        ],
    },
    {
        "id": "it-b1",
        "icon": "grid",
        "label": "IT English Core · B1",
        "tagline": "Разработка и созвоны",
        "topic": "it",
        "topic_label": "IT",
        "level": "B1",
        "fields": {
            "title": "IT English · Core",
            "description": "Ядро IT-лексики: деплой, стендап, ревью.",
        },
        "cards": [
            {
                "front": "to deploy",
                "back": "выкатывать, деплоить",
                "example": "We deploy on Fridays.",
            },
            {
                "front": "bugfix",
                "back": "исправление бага",
                "example": "This PR contains a bugfix.",
            },
            {"front": "stand-up", "back": "стендап", "example": "Stand-up is at 10 a.m."},
            {"front": "blocker", "back": "блокер", "example": "No blockers at the moment."},
            {"front": "pull request", "back": "пулл-реквест", "example": "Create a pull request."},
            {"front": "to review", "back": "проверять код", "example": "Could you review my code?"},
            {"front": "to merge", "back": "смержить", "example": "We can merge after approval."},
            {"front": "sprint", "back": "спринт", "example": "We have a two-week sprint."},
            {"front": "backlog", "back": "бэклог", "example": "Check the backlog."},
            {"front": "retrospective", "back": "ретроспектива", "example": "Retro is on Friday."},
        ],
    },
    {
        "id": "teens-b1",
        "icon": "users",
        "label": "Teens Digital Life · B1",
        "tagline": "Соцсети и медиа",
        "topic": "teens",
        "topic_label": "Подростки",
        "level": "B1",
        "fields": {
            "title": "Digital Life · B1",
            "description": "Слова о соцсетях, приватности и медиа для подростков.",
        },
        "cards": [
            {"front": "feed", "back": "лента", "example": "My feed is full of memes."},
            {"front": "follower", "back": "подписчик", "example": "She has 1k followers."},
            {"front": "privacy", "back": "приватность", "example": "Check your privacy settings."},
            {"front": "clickbait", "back": "кликбейт", "example": "This headline is clickbait."},
            {"front": "to post", "back": "публиковать", "example": "He posted a photo."},
            {"front": "comment", "back": "комментарий", "example": "Leave a kind comment."},
            {"front": "stream", "back": "стрим, трансляция", "example": "We watched the stream."},
            {"front": "trend", "back": "тренд", "example": "A new dance trend."},
        ],
    },
    {
        "id": "collocations-b2",
        "icon": "layers",
        "label": "Collocations · B2",
        "tagline": "make / do / take / get",
        "topic": "collocations",
        "topic_label": "Сочетания",
        "level": "B2",
        "fields": {
            "title": "Collocations · B2",
            "description": "Устойчивые сочетания с make, do, take и get.",
        },
        "cards": [
            {
                "front": "to make a decision",
                "back": "принимать решение",
                "example": "We made a decision quickly.",
            },
            {
                "front": "to do research",
                "back": "проводить исследование",
                "example": "She does research at uni.",
            },
            {
                "front": "to take responsibility",
                "back": "брать ответственность",
                "example": "He took responsibility.",
            },
            {
                "front": "to get feedback",
                "back": "получать обратную связь",
                "example": "We got useful feedback.",
            },
            {
                "front": "to make an effort",
                "back": "прилагать усилия",
                "example": "Make an effort daily.",
            },
            {
                "front": "to do a favour",
                "back": "оказать услугу",
                "example": "Could you do me a favour?",
            },
            {
                "front": "to take a break",
                "back": "делать перерыв",
                "example": "Let's take a break.",
            },
            {
                "front": "to get permission",
                "back": "получать разрешение",
                "example": "Get permission first.",
            },
            {
                "front": "to make progress",
                "back": "делать успехи",
                "example": "You make good progress.",
            },
            {
                "front": "to take notes",
                "back": "делать заметки",
                "example": "Take notes during the talk.",
            },
        ],
    },
    {
        "id": "ielts-b2",
        "exams": ["ielts"],
        "icon": "chart",
        "label": "IELTS Academic · B2",
        "tagline": "Графики и аргументы",
        "topic": "academic",
        "topic_label": "Академический",
        "level": "B2",
        "fields": {
            "title": "IELTS · Academic words B2",
            "description": "Академическая лексика: тренды, сравнения, аргументы.",
        },
        "cards": [
            {
                "front": "to increase",
                "back": "увеличиваться",
                "example": "Prices increased sharply.",
            },
            {"front": "to decrease", "back": "уменьшаться", "example": "Numbers decreased slowly."},
            {"front": "significant", "back": "значительный", "example": "A significant change."},
            {"front": "trend", "back": "тенденция", "example": "The trend is upward."},
            {"front": "to fluctuate", "back": "колебаться", "example": "Sales fluctuated in May."},
            {"front": "comparison", "back": "сравнение", "example": "In comparison, print fell."},
            {"front": "evidence", "back": "доказательство", "example": "There is no evidence."},
            {"front": "to argue", "back": "утверждать", "example": "Critics argue that…"},
            {"front": "conclusion", "back": "вывод", "example": "In conclusion, both rose."},
            {"front": "overview", "back": "общий обзор", "example": "Overall, online use grew."},
        ],
    },
    {
        "id": "support-c1",
        "icon": "headphones",
        "label": "Customer Support · C1",
        "tagline": "Эмпатия и решение проблем",
        "topic": "business",
        "topic_label": "Бизнес",
        "level": "C1",
        "fields": {
            "title": "Support · Advanced C1",
            "description": "Продвинутая лексика поддержки: эмпатия, эскалация, follow-up.",
        },
        "cards": [
            {"front": "to escalate", "back": "эскалировать", "example": "We escalated the ticket."},
            {"front": "workaround", "back": "обходное решение", "example": "Here is a workaround."},
            {
                "front": "to reassure",
                "back": "успокоить, заверить",
                "example": "I reassured the client.",
            },
            {
                "front": "follow-up",
                "back": "последующее письмо",
                "example": "I'll send a follow-up.",
            },
            {"front": "downtime", "back": "простой", "example": "Sorry for the downtime."},
            {
                "front": "to prioritise",
                "back": "расставлять приоритеты",
                "example": "We prioritised the fix.",
            },
            {
                "front": "resolution",
                "back": "решение (проблемы)",
                "example": "Thanks for the quick resolution.",
            },
            {"front": "to clarify", "back": "уточнять", "example": "Could you clarify the steps?"},
        ],
    },
]


def get_card_preset(preset_id):
    """Шаблон карточек по id или None."""
    return next((item for item in CARD_PRESETS if item["id"] == preset_id), None)


def card_preset_groups():
    """Шаблоны карточек, сгруппированные по уровням и экзаменационным трекам."""
    return group_items(CARD_PRESETS)


def create_cards_from_preset(assignment, preset_id, *, replace=False):
    """Добавить карточки шаблона в задание. Возвращает число добавленных."""
    from django.db.models import Max

    preset = get_card_preset(preset_id)
    if preset is None:
        raise LookupError(f"Неизвестный шаблон карточек: {preset_id}")
    if replace:
        assignment.cards.all().delete()
    start = (assignment.cards.aggregate(last=Max("order"))["last"] or 0) + 1
    cards = [
        Flashcard(
            assignment=assignment,
            front=item["front"][:300],
            back=item["back"][:300],
            example=item.get("example", "")[:500],
            order=start + index,
        )
        for index, item in enumerate(preset["cards"])
    ]
    Flashcard.objects.bulk_create(cards)
    return len(cards)


# ── Готовые формулировки блоков ───────────────────────────────────────────
BLOCK_SUGGESTIONS = [
    {
        "name": "A1–A2 · Starter Course",
        "id": "a1-a2-starter-course",
        "cefr_level": "A2",
        "description": "Базовый курс: to be, Present Simple, бытовая лексика, "
        "короткие диалоги и сообщения.",
    },
    {
        "name": "B1 · Intermediate English",
        "id": "b1-intermediate-english",
        "cefr_level": "B1",
        "description": "Времена группы Perfect, модальные глаголы, темы «работа, "
        "путешествия, технологии», связные тексты 150–200 слов.",
    },
    {
        "name": "B2 · Upper-Intermediate",
        "id": "b2-upper-intermediate",
        "cefr_level": "B2",
        "description": "Сложные времена, условные предложения, Passive, аргументативное "
        "письмо и дискуссия.",
    },
    {
        "name": "Grammar in Context",
        "id": "grammar-in-context",
        "cefr_level": "",
        "description": "Сквозной грамматический трек: от Present Simple до смешанных "
        "условных предложений с отработкой в речи и письме.",
    },
    {
        "name": "ОГЭ · Подготовка (9 класс)",
        "id": "oge-prep",
        "cefr_level": "A2",
        "exams": ["oge"],
        "description": "Форматы ОГЭ: аудирование, чтение, грамматика и лексика, "
        "письмо (электронное), говорение.",
    },
    {
        "name": "ЕГЭ · Подготовка (11 класс)",
        "id": "ege-prep",
        "cefr_level": "B2",
        "exams": ["ege"],
        "description": "Форматы ЕГЭ: письмо (email), проект, говорение (монолог и "
        "сравнение картинок), лексика высокого уровня.",
    },
    {
        "name": "IELTS Academic",
        "id": "ielts-academic",
        "cefr_level": "C1",
        "exams": ["ielts"],
        "description": "Task 1 (графики), Task 2 (эссе), стратегии чтения и аудирования, "
        "Speaking Parts 1–3.",
    },
    {
        "name": "Business English",
        "id": "business-english",
        "cefr_level": "B2",
        "description": "Деловая переписка, встречи, презентации, переговоры, "
        "бизнес-лексика и small talk.",
    },
    {
        "name": "Speaking Club",
        "id": "speaking-club",
        "cefr_level": "B1",
        "description": "Разговорная практика: обсуждения, дебаты, ролевые ситуации, "
        "работа над беглостью и произношением.",
    },
    {
        "name": "Phonetics & Pronunciation",
        "id": "phonetics-pronunciation",
        "cefr_level": "",
        "description": "Звуки, ударение, интонация, linking: минимальные пары, "
        "shadowing, скороговорки.",
    },
    {
        "name": "Travel English · B1",
        "id": "travel-english-b1",
        "cefr_level": "B1",
        "description": "Аэропорт, бронирование, жалобы, описание мест — лексика путешествий.",
    },
    {
        "name": "Movie Time · A2–B1",
        "id": "movie-time-a2-b1",
        "cefr_level": "B1",
        "description": "Фильмы, сериалы, рецензии: лексика эмоций, описание сюжета, выражение мнения.",
    },
    {
        "name": "IT English · B1–B2",
        "id": "it-english-b1-b2",
        "cefr_level": "B2",
        "description": "Разработка, встречи, документация: agile-лексика, small talk для созвонов.",
    },
    {
        "name": "Happy Learning · Marathon",
        "id": "happy-learning-marathon",
        "cefr_level": "A2",
        "description": "Марафон на 5 дней: ежедневные задания, словарь и мягкая геймификация.",
    },
    {
        "name": "A2 · Everyday Communication",
        "id": "a2-everyday-communication",
        "cefr_level": "A2",
        "description": "Диалоги и короткие сообщения: знакомство, просьбы, покупки, планы, самочувствие и город.",
    },
    {
        "name": "B1 · Real-world English",
        "id": "b1-real-world-english",
        "cefr_level": "B1",
        "description": "Практический английский для жизни: сервис, путешествия, новости, мнение и решение проблем.",
    },
    {
        "name": "B2 · Academic Skills",
        "id": "b2-academic-skills",
        "cefr_level": "B2",
        "description": "Академическая лексика, конспектирование, графики, аргументативное эссе и презентация источников.",
    },
    {
        "name": "English for Parents & Children",
        "id": "english-for-parents-children",
        "cefr_level": "A1",
        "description": "Игровые мини-уроки: семья, игрушки, еда, движение, песни, команды и простые фразы.",
    },
    {
        "name": "Newsroom · Media Literacy",
        "id": "newsroom-media-literacy",
        "cefr_level": "B2",
        "description": "Заголовки, факты и мнения, проверка источников, краткое резюме и обсуждение новостей.",
    },
    {
        "name": "English for Customer Support",
        "id": "english-for-customer-support",
        "cefr_level": "B1",
        "description": "Чат и телефонная поддержка: уточнение проблемы, эмпатия, инструкции, эскалация и follow-up письмо.",
    },
]

# ── Готовые формулировки тем ───────────────────────────────────────────────
TOPIC_SUGGESTIONS = [
    {
        "title": "Present Simple vs Present Continuous",
        "id": "present-simple-vs-present-continuous",
        "level": "A1",
        "description": "Регулярные действия против действий сейчас; "
        "глаголы состояния (know, believe, own).",
        "skills": ["grammar"],
    },
    {
        "title": "Past Simple vs Past Continuous",
        "id": "past-simple-vs-past-continuous",
        "level": "A2",
        "description": "Завершённые действия и фон действия; while, when, as.",
        "skills": ["grammar"],
    },
    {
        "title": "Present Perfect: опыт и результат",
        "id": "present-perfect-opyt-i-rezultat",
        "level": "A2",
        "description": "ever, never, already, yet, just, for, since; "
        "отличие от Past Simple по маркерам времени.",
        "skills": ["grammar"],
    },
    {
        "title": "Будущее время: will / going to / Present Continuous",
        "id": "buduschee-vremya-will-going-to-present-continuou",
        "level": "A2",
        "description": "Спонтанное решение, план, договорённость; предсказания и намерения.",
        "skills": ["grammar"],
    },
    {
        "title": "Модальные глаголы: возможность, обязанность, совет",
        "id": "modalnye-glagoly-vozmozhnost-obyazannost-sovet",
        "level": "A2",
        "description": "can, could, must, have to, should, might, may; оттенки вежливости.",
        "skills": ["grammar"],
    },
    {
        "title": "Условные предложения 0–2",
        "id": "uslovnye-predlozheniya-0-2",
        "level": "B1",
        "description": "Zero, First, Second Conditionals; unless, as long as.",
        "skills": ["grammar"],
    },
    {
        "title": "Passive Voice",
        "id": "passive-voice",
        "level": "B1",
        "description": "Формы пассива в основных временах, агент и его опущение, "
        "безличные конструкции.",
        "skills": ["grammar"],
    },
    {
        "title": "Reported Speech",
        "id": "reported-speech",
        "level": "B1",
        "description": "Согласование времён, вопросы и просьбы в косвенной речи.",
        "skills": ["grammar"],
    },
    {
        "title": "Артикли и квантификаторы",
        "id": "artikli-i-kvantifikatory",
        "level": "A2",
        "description": "a/an, the, zero article; some/any, much/many, a few/a little.",
        "skills": ["grammar"],
    },
    {
        "title": "Фразовые глаголы: работа и учёба",
        "id": "frazovye-glagoly-rabota-i-ucheba",
        "level": "B1",
        "description": "carry out, put off, look into, come up with, hand in, catch up on.",
        "skills": ["vocabulary"],
    },
    {
        "title": "Коллокации: do / make / take / have",
        "id": "kollokatsii-do-make-take-have",
        "level": "A2",
        "description": "Устойчивые сочетания и типичные ошибки русскоязычных.",
        "skills": ["vocabulary"],
    },
    {
        "title": "Словообразование: префиксы и суффиксы",
        "id": "slovoobrazovanie-prefiksy-i-suffiksy",
        "level": "B1",
        "description": "Таблицы производных слов, отрицательные префиксы, "
        "форматы экзаменационных заданий.",
        "skills": ["vocabulary"],
    },
    {
        "title": "Лексика: Travel and Transport",
        "id": "leksika-travel-and-transport",
        "level": "A2",
        "description": "Поездки, аэропорт, бронирование, жалобы; готовый набор карточек.",
        "skills": ["vocabulary"],
    },
    {
        "title": "Лексика: Work and Careers",
        "id": "leksika-work-and-careers",
        "level": "B1",
        "description": "Резюме, собеседование, должностные обязанности, удалённая работа.",
        "skills": ["vocabulary"],
    },
    {
        "title": "Лексика: Food and Health",
        "id": "leksika-food-and-health",
        "level": "A2",
        "description": "Питание, привычки, спорт; описание картинки и мини-диалоги.",
        "skills": ["vocabulary"],
    },
    {
        "title": "Лексика: Technology and Media",
        "id": "leksika-technology-and-media",
        "level": "B1",
        "description": "Гаджеты, соцсети, цифровая гигиена, аргументы «за и против».",
        "skills": ["vocabulary"],
    },
    {
        "title": "Средства связи для эссе",
        "id": "sredstva-svyazi-dlya-esse",
        "level": "B1",
        "description": "Linking words по функциям: добавление, контраст, причина, вывод.",
        "skills": ["writing"],
    },
    {
        "title": "Описание графиков и диаграмм",
        "id": "opisanie-grafikov-i-diagramm",
        "level": "B2",
        "description": "Язык трендов (increase, fluctuate, peak), структура отчёта IELTS Task 1.",
        "skills": ["writing"],
    },
    {
        "title": "Email и письмо: формальный и неформальный регистр",
        "id": "email-i-pismo-formalnyy-i-neformalnyy-registr",
        "level": "B1",
        "description": "Приветствия, формулировки просьб, вежливые отказы, подпись.",
        "skills": ["writing"],
    },
    {
        "title": "Описательное письмо: place, person, event",
        "id": "opisatelnoe-pismo-place-person-event",
        "level": "A2",
        "description": "Порядок прилагательных, сенсорная лексика, структура описания.",
        "skills": ["writing"],
    },
    {
        "title": "Small talk и светская беседа",
        "id": "small-talk-i-svetskaya-beseda",
        "level": "A2",
        "description": "Безопасные темы, вопросы-продолжения, вежливое завершение разговора.",
        "skills": ["speaking"],
    },
    {
        "title": "Дебаты: аргумент и контраргумент",
        "id": "debaty-argument-i-kontrargument",
        "level": "B2",
        "description": "Формулировка позиции, возражения, hedging (it seems, arguably).",
        "skills": ["speaking"],
    },
    {
        "title": "Описание картинки (экзаменационная задача)",
        "id": "opisanie-kartinki-ekzamenatsionnaya-zadacha",
        "level": "A2",
        "exams": ["oge", "ege"],
        "description": "План монолога: что видно, где, что происходит, предположения и вывод.",
        "skills": ["speaking"],
    },
    {
        "title": "Произношение: ударение и интонация",
        "id": "proiznoshenie-udarenie-i-intonatsiya",
        "level": "A1",
        "description": "Словесное ударение, sentence stress, восходящая и нисходящая интонация.",
        "skills": ["speaking"],
    },
    {
        "title": "Чтение: skimming и scanning",
        "id": "chtenie-skimming-i-scanning",
        "level": "B1",
        "description": "Стратегии поиска информации и определения главной идеи, "
        "работа с незнакомой лексикой.",
        "skills": ["reading"],
    },
    {
        "title": "Аудирование: конспект и ключевые слова",
        "id": "audirovanie-konspekt-i-klyuchevye-slova",
        "level": "B1",
        "description": "Note-taking, прогнозирование ответа, ловушки «похожее звучание».",
        "skills": ["listening"],
    },
    {
        "title": "Travelling and weather",
        "id": "travelling-and-weather",
        "level": "A2",
        "description": "Let's talk about the Scandinavian countries on the example of Denmark: description, listening, vocabulary.",
        "skills": ["vocabulary", "listening"],
    },
    {
        "title": "Movie Time: describing a plot",
        "id": "movie-time-describing-a-plot",
        "level": "A2",
        "description": "Warm-up, Vocabulary (genres), Listening (trailer), Speaking, Writing a review — пять секций урока.",
        "skills": ["speaking", "writing"],
    },
    {
        "title": "Group Lessons: virtual class",
        "id": "group-lessons-virtual-class",
        "level": "B1",
        "description": "Виртуальный класс: чат, реакции, таймер, интерактивная доска — онлайн-механики урока.",
        "skills": ["speaking", "listening"],
    },
    {
        "title": "Word Formation from Letters",
        "id": "word-formation-from-letters",
        "level": "A1",
        "description": "Anagram and sentence builder: соберите слово из букв, предложение из слов — новые типы автопроверки.",
        "skills": ["vocabulary", "grammar"],
    },
    {
        "title": "Sorting into Columns",
        "id": "sorting-into-columns",
        "level": "A1",
        "description": "Распределение по колонкам: countable/uncountable, formal/informal, British/American.",
        "skills": ["vocabulary"],
    },
    {
        "title": "Articles: a, an, the or zero article",
        "id": "articles-a-an-the-or-zero-article",
        "level": "A2",
        "description": "Выбор артикля с исчисляемыми и неисчисляемыми существительными, географией и уникальными объектами.",
        "skills": ["grammar"],
    },
    {
        "title": "Modal verbs: advice, obligation and possibility",
        "id": "modal-verbs-advice-obligation-and-possibility",
        "level": "A2",
        "description": "must, have to, should, may, might и could в бытовых и рабочих ситуациях.",
        "skills": ["grammar", "speaking"],
    },
    {
        "title": "Phrasal verbs for daily life",
        "id": "phrasal-verbs-for-daily-life",
        "level": "B1",
        "description": "get up, find out, look after, put off, run out of: значение, контекст и личные примеры.",
        "skills": ["vocabulary"],
    },
    {
        "title": "Writing an opinion paragraph",
        "id": "writing-an-opinion-paragraph",
        "level": "B1",
        "description": "Тезис, причина, пример и вывод в одном связном абзаце; linking words и hedging.",
        "skills": ["writing"],
    },
    {
        "title": "A2 Listening: announcements and directions",
        "id": "a2-listening-announcements-and-directions",
        "level": "A2",
        "description": "Понимание коротких объявлений, чисел, времени, маршрутов и перефразированной информации.",
        "skills": ["listening"],
    },
    {
        "title": "Customer support: clarify and reassure",
        "id": "customer-support-clarify-and-reassure",
        "level": "B1",
        "description": "Ролевая лексика поддержки: уточнить проблему, проявить эмпатию, дать инструкцию и завершить диалог.",
        "skills": ["speaking", "vocabulary"],
    },
    {
        "title": "News headlines and source checking",
        "id": "news-headlines-and-source-checking",
        "level": "B2",
        "description": "Сокращённые заголовки, факт или мнение, надёжность источника и короткое summary.",
        "skills": ["reading", "vocabulary"],
    },
]


# ── Группировка по уровням (порядок в формах учителя) ─────────────────────


def assignment_preset_groups():
    """Шаблоны заданий по уровням: A1 → C2, затем экзаменационные треки."""
    return group_items(ASSIGNMENT_PRESETS)


def block_suggestion_groups():
    """Готовые формулировки блоков по уровням, отдельно экзамены."""
    return group_items(BLOCK_SUGGESTIONS, name_key="name")


def topic_suggestion_groups():
    """Готовые формулировки тем по уровням, отдельно экзамены."""
    return group_items(TOPIC_SUGGESTIONS, name_key="title")


def _create_questions(assignment, questions):
    """Создать пункты теста из словарей (ИИ-помощник и импорт контента)."""
    for order, data in enumerate(questions, start=1):
        question = Question.objects.create(
            assignment=assignment,
            kind=data["kind"],
            text=data["text"],
            points=data.get("points", 1),
            explanation=data.get("explanation", ""),
            order=order,
        )
        Choice.objects.bulk_create(
            [
                Choice(
                    question=question,
                    text=choice["text"],
                    match_text=choice.get("match_text", ""),
                    is_correct=bool(choice.get("correct")),
                    # У текста с пропусками номер пропуска важнее позиции
                    # варианта: проверка группирует ответы именно по нему.
                    order=choice.get("gap", position),
                )
                for position, choice in enumerate(data["choices"], start=1)
            ]
        )
