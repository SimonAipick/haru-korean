"""Books and free worksheets for the Haru Korean site.

Each worksheet is a set of pages taken from one of the Haru Korean Workbooks.
`pages` are 0-based page indexes in that book's interior PDF.
`guide` is HTML shown on the worksheet page (keep it useful on its own).
"""

import os
from pathlib import Path

# Book source files (only needed by make_assets.py, not by build.py).
# Default: the products/ folder next to this project; override with HARU_PRODUCTS.
PRODUCTS = os.environ.get("HARU_PRODUCTS", str(Path(__file__).resolve().parents[2] / "products"))

BOOKS = {
    "hangul": {
        "title": "Korean Hangul Handwriting Workbook",
        "short": "the 40 letters, syllable blocks and 560 everyday words",
        "asin": "B0HQ7M7YFH",
        "pages": 124,
        "pdf": f"{PRODUCTS}/kdp-hangul-workbook/Korean_Hangul_Handwriting_Workbook_interior.pdf",
        "cover": f"{PRODUCTS}/kdp-hangul-workbook/미리보기_앞표지.jpg",
    },
    "numbers": {
        "title": "Korean Numbers Workbook",
        "short": "Sino-Korean and native numbers, counters, time, dates and money",
        "asin": "B0HRP575NW",
        "pages": 96,
        "pdf": f"{PRODUCTS}/queue/submitted/2026-11-09/kdp-korean-numbers/Korean_Numbers_Workbook_interior.pdf",
        "cover": f"{PRODUCTS}/queue/submitted/2026-11-09/kdp-korean-numbers/미리보기_앞표지.jpg",
    },
    "food": {
        "title": "Korean Food Vocabulary Workbook",
        "short": "208 food words and 24 restaurant phrases",
        "asin": "B0HRF8ZG1M",
        "pages": 76,
        "pdf": f"{PRODUCTS}/queue/submitted/2026-11-12/kdp-korean-food/Korean_Food_Vocabulary_Workbook_interior.pdf",
        "cover": f"{PRODUCTS}/queue/submitted/2026-11-12/kdp-korean-food/미리보기_앞표지.jpg",
    },
    "kdrama": {
        "title": "K-Drama & K-Pop Korean Phrases Workbook",
        "short": "132 phrases fans hear every day, in casual and polite forms",
        "asin": "B0HRWBVHCW",
        "pages": 62,
        "pdf": f"{PRODUCTS}/queue/submitted/2026-11-15/kdp-kdrama-phrases/KDrama_KPop_Korean_Phrases_Workbook_interior.pdf",
        "cover": f"{PRODUCTS}/queue/submitted/2026-11-15/kdp-kdrama-phrases/미리보기_앞표지.jpg",
    },
    "travel": {
        "title": "Korean Travel Phrases Workbook",
        "short": "108 polite phrases for airports, taxis, hotels and shops",
        "asin": "B0HS6MD4CL",
        "pages": 58,
        "pdf": f"{PRODUCTS}/queue/submitted/2026-11-18/kdp-korean-travel/Korean_Travel_Phrases_Workbook_interior.pdf",
        "cover": f"{PRODUCTS}/queue/submitted/2026-11-18/kdp-korean-travel/미리보기_앞표지.jpg",
    },
    "kids": {
        "title": "Hangul Tracing for Kids",
        "short": "big-letter tracing, stroke order and 80 picture words for ages 4–8",
        "asin": "B0HST74V7L",
        "pages": 90,
        "pdf": f"{PRODUCTS}/queue/submitted/2026-11-21/kdp-hangul-kids/Hangul_Tracing_for_Kids_interior.pdf",
        "cover": f"{PRODUCTS}/queue/submitted/2026-11-21/kdp-hangul-kids/미리보기_앞표지.jpg",
    },
    "verbs": {
        "title": "Korean Verbs & Adjectives Starter Workbook",
        "short": "120 essential words in the polite present tense",
        "asin": "B0HSTDD1YZ",
        "pages": 76,
        "pdf": f"{PRODUCTS}/queue/submitted/2026-11-24/kdp-korean-verbs/Korean_Verbs_Adjectives_Workbook_interior.pdf",
        "cover": f"{PRODUCTS}/queue/submitted/2026-11-24/kdp-korean-verbs/미리보기_앞표지.jpg",
    },
    "particles": {
        "title": "Korean Particles Workbook",
        "short": "은/는, 이/가, 을/를, 에, 에서 and more, with 78 example sentences",
        "asin": "B0HT7RNKP7",
        "pages": 62,
        "pdf": f"{PRODUCTS}/queue/submitted/2026-11-27/kdp-korean-particles/Korean_Particles_Workbook_interior.pdf",
        "cover": f"{PRODUCTS}/queue/submitted/2026-11-27/kdp-korean-particles/미리보기_앞표지.jpg",
    },
    "reading": {
        "title": "Korean Reading Practice Workbook",
        "short": "24 easy short stories with word lists, questions and English translations",
        "asin": "",  # in review on 2026-12-05; fill in once live
        "pages": 74,
        "pdf": f"{PRODUCTS}/queue/submitted/2026-11-30/kdp-korean-reading/Korean_Reading_Practice_Workbook_interior.pdf",
        "cover": f"{PRODUCTS}/queue/submitted/2026-11-30/kdp-korean-reading/미리보기_앞표지.jpg",
    },
}

SERIES_ORDER = ["hangul", "numbers", "food", "kdrama", "travel", "kids", "verbs", "particles", "reading"]

GROUPS = ["Hangul (the Korean alphabet)", "Vocabulary & phrases", "Grammar & reading"]

WORKSHEETS = [
    {
        "slug": "hangul-consonants-tracing",
        "group": GROUPS[0],
        "book": "hangul",
        "pages": [3] + list(range(4, 18)),
        "previews": [1, 2],
        "title": "Hangul Consonants Tracing Worksheets",
        "h1": "Hangul consonants tracing worksheets (free PDF)",
        "summary": "One page for each of the 14 basic consonants, ㄱ to ㅎ, with its name, sound and an example word, then rows of gray letters to trace and empty boxes to write on your own.",
        "meta": "Free printable PDF: trace and write the 14 basic Korean consonants (ㄱ ㄴ ㄷ ㄹ ㅁ ㅂ ㅅ ㅇ ㅈ ㅊ ㅋ ㅌ ㅍ ㅎ), with letter names, sounds and example words.",
        "guide": """
<h2>What's in the PDF</h2>
<ul>
<li>A one-page chart of all 40 Hangul letters (19 consonants and 21 vowels)</li>
<li>14 tracing pages, one per basic consonant: ㄱ ㄴ ㄷ ㄹ ㅁ ㅂ ㅅ ㅇ ㅈ ㅊ ㅋ ㅌ ㅍ ㅎ</li>
<li>Each page shows the letter's name (기역, 니은 …), its sound in English letters and an example word</li>
</ul>
<h2>How to use it</h2>
<ol>
<li>Say the letter's sound out loud before you write it.</li>
<li>Trace the gray letters first. Go slowly: Korean strokes run top to bottom and left to right.</li>
<li>Fill the empty boxes from memory, then cover the page and write the letter once more.</li>
</ol>
<h2>Sounds that trip up beginners</h2>
<ul>
<li><b>ㄱ, ㄷ, ㅂ, ㅈ</b> sit between English g/k, d/t, b/p and j/ch. At the start of a word they sound closer to k, t, p and ch; between vowels they soften to g, d, b and j.</li>
<li><b>ㄹ</b> is a quick tap, like the "tt" in American "butter", and becomes an "l" at the end of a syllable.</li>
<li><b>ㅇ</b> is silent at the start of a syllable and sounds like "ng" at the end, as in 강 (gang, river).</li>
<li><b>ㅋ, ㅌ, ㅍ, ㅊ</b> are the "breathy" versions of ㄱ, ㄷ, ㅂ, ㅈ. Hold a hand in front of your mouth and you should feel a puff of air.</li>
</ul>
""",
    },
    {
        "slug": "hangul-vowels-tracing",
        "group": GROUPS[0],
        "book": "hangul",
        "pages": [3] + list(range(23, 33)),
        "previews": [1, 2],
        "title": "Hangul Vowels Tracing Worksheets",
        "h1": "Hangul vowels tracing worksheets (free PDF)",
        "summary": "The 10 basic Korean vowels, ㅏ to ㅣ, one page each, with the sound, an example word and tracing rows.",
        "meta": "Free printable PDF to practice the 10 basic Korean vowels (ㅏ ㅑ ㅓ ㅕ ㅗ ㅛ ㅜ ㅠ ㅡ ㅣ) with sounds, example words and tracing rows.",
        "guide": """
<h2>What's in the PDF</h2>
<ul>
<li>The full Hangul chart, so you can see where each vowel fits</li>
<li>10 tracing pages: ㅏ ㅑ ㅓ ㅕ ㅗ ㅛ ㅜ ㅠ ㅡ ㅣ</li>
<li>Each page has the vowel's sound (a, ya, eo, yeo …) and an example word</li>
</ul>
<h2>Two patterns that make vowels easy</h2>
<ul>
<li><b>One extra stroke adds a "y" sound.</b> ㅏ (a) becomes ㅑ (ya), ㅓ (eo) becomes ㅕ (yeo), ㅗ (o) becomes ㅛ (yo) and ㅜ (u) becomes ㅠ (yu).</li>
<li><b>Tall vowels sit to the right, flat vowels sit underneath.</b> ㅏ ㅓ ㅣ go to the right of a consonant (가, 거, 기). ㅗ ㅜ ㅡ go below it (고, 구, 그). This decides how every syllable block is drawn.</li>
</ul>
<h2>Sounds to listen for</h2>
<ul>
<li><b>ㅓ (eo)</b> is like the "u" in "fun", with the mouth a little more open. It is not "e" and not "o".</li>
<li><b>ㅡ (eu)</b> has no English match: smile slightly and say "oo" without rounding your lips.</li>
<li>A vowel never stands alone in writing. When there is no consonant sound, Korean puts the silent ㅇ in front: 아, 어, 오, 우, 으, 이.</li>
</ul>
""",
    },
    {
        "slug": "korean-syllable-blocks-worksheet",
        "group": GROUPS[0],
        "book": "hangul",
        "pages": list(range(44, 48)),
        "previews": [0, 1],
        "title": "Korean Syllable Blocks Worksheet (가 나 다)",
        "h1": "Korean syllable blocks worksheet: 가, 나, 다 (free PDF)",
        "summary": "Learn how consonants and vowels stack into syllable blocks, then trace the ㄱ, ㄴ and ㄷ rows with every basic vowel: 가 갸 거 겨 고 교 구 규 그 기 and more.",
        "meta": "Free printable PDF: how Korean syllable blocks work, with tracing rows for 가갸거겨고교구규그기, 나냐너녀… and 다댜더뎌….",
        "guide": """
<h2>What's in the PDF</h2>
<ul>
<li>One explanation page: how a consonant and a vowel join into a square block, with examples like 가, 노, 산 and 물</li>
<li>Three tracing pages: ㄱ, ㄴ and ㄷ with each of the 10 basic vowels</li>
</ul>
<h2>The rule in one minute</h2>
<p>Every Korean syllable starts with a consonant and has a vowel. If the vowel is tall (ㅏ ㅑ ㅓ ㅕ ㅣ), it goes to the right: 가, 너, 디. If it is flat (ㅗ ㅛ ㅜ ㅠ ㅡ), it goes underneath: 고, 뇨, 두. A third letter, the final consonant (받침), sits at the bottom: 각, 난, 달.</p>
<p>Write each block so it fills an even square. Tall-vowel blocks are narrow on the left; flat-vowel blocks are short on top.</p>
<h2>Tip</h2>
<p>Read each row out loud as you trace it: ga, gya, geo, gyeo, go, gyo, gu, gyu, geu, gi. Hearing the vowel change while the consonant stays the same is the fastest way to lock the vowels in.</p>
""",
    },
    {
        "slug": "hangul-tracing-for-kids",
        "group": GROUPS[0],
        "book": "kids",
        "pages": [4, 6, 7, 8, 9, 10, 11, 37, 38],
        "previews": [1, 2],
        "title": "Hangul Tracing Worksheets for Kids",
        "h1": "Hangul tracing worksheets for kids (free PDF, ages 4–8)",
        "summary": "Big letters with numbered strokes and arrows, a picture word for each letter and simple first words to trace. Includes ㄱ, ㄴ, ㄷ and the vowels ㅏ and ㅑ.",
        "meta": "Free printable Korean alphabet worksheets for children: large Hangul letters with stroke order numbers, picture words and tracing for ㄱ ㄴ ㄷ ㅏ ㅑ.",
        "guide": """
<h2>What's in the PDF</h2>
<ul>
<li>A chart of the 24 basic Hangul letters</li>
<li>Letter pages for ㄱ, ㄴ and ㄷ: a large letter with numbered strokes and arrows, a picture word (가방 bag, 나무 tree, 달 moon) and big boxes to trace</li>
<li>"Words with…" pages: three picture words for each letter to trace, plus a find-the-letter row</li>
<li>Vowel pages for ㅏ and ㅑ with 아기 (baby) and 야구 (baseball)</li>
</ul>
<h2>For parents and teachers</h2>
<ul>
<li>You don't need to speak Korean. Every word has romanization and an English meaning.</li>
<li>Have your child say the picture word first, then point to the letter it starts with.</li>
<li>Follow the stroke numbers. Getting the order right early makes handwriting neater later.</li>
<li>Five or ten minutes a day works better than one long session.</li>
</ul>
""",
    },
    {
        "slug": "sino-korean-numbers-worksheet",
        "group": GROUPS[1],
        "book": "numbers",
        "pages": [4] + list(range(7, 18)),
        "previews": [1, 2],
        "title": "Sino-Korean Numbers Worksheet (0–10)",
        "h1": "Sino-Korean numbers worksheet: 영 to 십, 0–10 (free PDF)",
        "summary": "Trace and write the Sino-Korean numbers 영, 일, 이, 삼, 사, 오, 육, 칠, 팔, 구, 십, with a page that explains when Korean uses this system and when it uses native numbers.",
        "meta": "Free printable PDF to learn Sino-Korean numbers 0 to 10 (영 일 이 삼 사 오 육 칠 팔 구 십) with tracing rows and when to use them.",
        "guide": """
<h2>What's in the PDF</h2>
<ul>
<li>"Two ways to count": a one-page guide to Sino-Korean and native Korean numbers</li>
<li>11 tracing pages, one for each number from 0 to 10, with pronunciation notes</li>
</ul>
<h2>When to use Sino-Korean numbers</h2>
<p>Korean has two number systems. The Sino-Korean one (일, 이, 삼 …) is used for:</p>
<ul>
<li>money: 오천 원 (5,000 won)</li>
<li>dates: 삼월 십일 (March 10)</li>
<li>minutes and seconds: 이십 분 (20 minutes)</li>
<li>phone numbers, floors, bus numbers and math</li>
</ul>
<p>Native numbers (하나, 둘, 셋 …) are used for counting things and people, for age, and for the hour when telling time.</p>
<h2>Building bigger numbers</h2>
<p>Once you know 1 to 10, you can say anything up to 99: 십일 is 11 (ten-one), 이십 is 20 (two-ten) and 이십삼 is 23 (two-ten-three).</p>
""",
    },
    {
        "slug": "native-korean-numbers-worksheet",
        "group": GROUPS[1],
        "book": "numbers",
        "pages": list(range(34, 44)),
        "previews": [0, 3],
        "title": "Native Korean Numbers Worksheet (1–10)",
        "h1": "Native Korean numbers worksheet: 하나 to 열, 1–10 (free PDF)",
        "summary": "Trace and write the native Korean numbers 하나, 둘, 셋, 넷, 다섯, 여섯, 일곱, 여덟, 아홉, 열, including the short forms 한, 두, 세, 네 used before counters.",
        "meta": "Free printable PDF for native Korean numbers 1–10 (하나 둘 셋 넷 다섯 여섯 일곱 여덟 아홉 열) and their short forms before counters.",
        "guide": """
<h2>What's in the PDF</h2>
<ul>
<li>10 tracing pages, one per number from 1 to 10</li>
<li>Pages for 1 to 4 also practice the short forms 한, 두, 세, 네</li>
</ul>
<h2>When to use native numbers</h2>
<ul>
<li>Counting things: 사과 세 개 (three apples)</li>
<li>Counting people: 두 명 (two people)</li>
<li>Age: 스물다섯 살 (25 years old)</li>
<li>The hour when telling time: 세 시 (three o'clock). The minutes use Sino-Korean numbers.</li>
</ul>
<h2>The short forms</h2>
<p>Before a counter word, 하나, 둘, 셋, 넷 and 스물 lose their last sound: 한 개, 두 개, 세 개, 네 개, 스무 개. Everything else stays the same: 다섯 개, 여섯 개.</p>
""",
    },
    {
        "slug": "korean-food-words-worksheet",
        "group": GROUPS[1],
        "book": "food",
        "pages": [4] + list(range(6, 16)),
        "previews": [1, 3],
        "title": "Korean Food Words Worksheet",
        "h1": "Korean food words worksheet: kimchi, bibimbap and more (free PDF)",
        "summary": "Ten famous Korean dishes to read, trace and write, from 김치 and 비빔밥 to 떡볶이 and 삼겹살, plus a page on how Korean dish names are built.",
        "meta": "Free printable Korean food vocabulary worksheet: trace 김치, 비빔밥, 불고기, 김밥, 떡볶이, 삼겹살, 냉면, 삼계탕, 떡국 and 미역국 with romanization and meanings.",
        "guide": """
<h2>What's in the PDF</h2>
<ul>
<li>"How dish names work": common endings like -밥 (rice), -국 and -탕 (soup), -찌개 (stew) and -볶음 (stir-fried)</li>
<li>10 star dishes, one page each: 김치, 비빔밥, 불고기, 김밥, 떡볶이, 삼겹살, 냉면, 삼계탕, 떡국, 미역국</li>
<li>Each page shows what the name is made of, with romanization and an English meaning</li>
</ul>
<h2>Why learn food words first</h2>
<p>Menus are where most visitors first need to read Hangul, and dish names repeat the same few building blocks. Learn 밥, 국, 찌개, 고기 and 볶음 and you can guess dozens of dishes you have never seen.</p>
<h2>Tip</h2>
<p>After tracing, try reading a real Korean menu online. Look for the endings first, then the main ingredient.</p>
""",
    },
    {
        "slug": "korean-travel-phrases-worksheet",
        "group": GROUPS[1],
        "book": "travel",
        "pages": [5, 6, 7, 8, 21, 44],
        "previews": [1, 2],
        "title": "Korean Travel Phrases Worksheet",
        "h1": "Korean travel phrases worksheet (free PDF)",
        "summary": "The polite basics for a trip to Korea: six sentence patterns that cover most situations, everyday phrases to read and trace, a taxi card you can fill in, and the emergency numbers.",
        "meta": "Free printable Korean travel phrases PDF: polite sentence patterns, basic phrases to trace, a fill-in taxi address card and emergency numbers in Korea.",
        "guide": """
<h2>What's in the PDF</h2>
<ul>
<li>"Always polite": why every phrase uses the polite -요 form and how to say thank you and sorry</li>
<li>Six sentence patterns for any trip, such as <b>___ 주세요</b> (please give me ___)</li>
<li>Two pages of travel basics to read and trace</li>
<li>A taxi card: write your hotel address on it and show it to the driver</li>
<li>Numbers to know in an emergency</li>
</ul>
<h2>The one pattern to learn first</h2>
<p><b>___ 주세요 (juseyo)</b> means "please give me ___" or "please do ___". 물 주세요 (water, please). 이거 주세요 (this one, please). 여기로 가 주세요 (please go here). It works in shops, cafés, restaurants and taxis.</p>
""",
    },
    {
        "slug": "korean-particles-worksheet",
        "group": GROUPS[2],
        "book": "particles",
        "pages": [5, 6, 9, 10, 12, 13, 15, 60],
        "previews": [2, 6],
        "title": "Korean Particles Worksheet: 은/는 and 이/가",
        "h1": "Korean particles worksheet: 은/는 vs 이/가 (free PDF)",
        "summary": "A plain-English explanation of what particles are, the consonant/vowel rule that picks the right form, the topic marker 은/는, the subject marker 이/가, a page on when to use which, and a one-page chart of every common particle.",
        "meta": "Free printable PDF explaining Korean particles 은/는 and 이/가 with example sentences to trace, a consonant/vowel rule and a full particle chart.",
        "guide": """
<h2>What's in the PDF</h2>
<ul>
<li>What is a particle? A one-page introduction</li>
<li>Consonant or vowel? The rule that chooses 은 or 는, 이 or 가, 을 or 를</li>
<li>Topic marker 은/는 with example sentences to read and trace</li>
<li>Subject marker 이/가 with example sentences</li>
<li>은/는 or 이/가? The question every learner asks</li>
<li>A one-page chart of the common particles</li>
</ul>
<h2>The short answer to 은/는 vs 이/가</h2>
<ul>
<li>Use <b>은/는</b> for the topic you are talking about, often something already known, and for contrast: 저는 학생이에요 (as for me, I'm a student).</li>
<li>Use <b>이/가</b> for new information and to point at who or what does something: 누가 왔어요? 민수가 왔어요 (who came? Minsu came).</li>
<li>After a consonant, use 은 and 이. After a vowel, use 는 and 가: 책은, 차는, 책이, 차가.</li>
</ul>
""",
    },
    {
        "slug": "korean-short-stories-for-beginners",
        "group": GROUPS[2],
        "book": "reading",
        "pages": [4, 7, 8, 9, 10, 59],
        "previews": [1, 2],
        "title": "Korean Short Stories for Beginners",
        "h1": "Korean short stories for beginners: 2 free stories with questions (PDF)",
        "summary": "Two short, easy Korean stories with a word list before each one, true/false and comprehension questions, a line to trace and copy, a short writing task and the English translations.",
        "meta": "Free printable beginner Korean reading practice: two short stories (저는 유나예요, 우리 집) with word lists, questions, tracing and English translations.",
        "guide": """
<h2>What's in the PDF</h2>
<ul>
<li>"Before you read": the verb comes last, sounds move to the next syllable, and the question words you will see</li>
<li>Story 1, 저는 유나예요 (I'm Yuna), and story 2, 우리 집 (My Home), each with a word list</li>
<li>After each story: true or false, questions to answer in Korean, a sentence to trace and copy and a "your turn" writing task</li>
<li>The English translations</li>
</ul>
<h2>How to read a story</h2>
<ol>
<li>Read the word list first and say each word out loud.</li>
<li>Read the story once without looking at the English.</li>
<li>Answer the questions, then check the translation.</li>
<li>Read the story again out loud. It should feel much easier the second time.</li>
</ol>
<p>The stories use the polite present tense (-아요/-어요), the form you hear most in everyday Korean.</p>
""",
    },
]
