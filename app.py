import json
import os
import re
import unicodedata
import uuid
from datetime import datetime
from zoneinfo import ZoneInfo

import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="English 7 – First Term Final Revision",
    page_icon="📘",
    layout="wide",
)

# ---------------------------------------------------------------------
# QUESTION BANK transcribed from tracnghiem7.docx (First Term Final Test Revision).
# Correct answers are indexed from 0 (A=0, B=1, C=2, D=3).
# ---------------------------------------------------------------------
MCQ = [
    # ======================== REVISION LTT ========================
    {"part": "Revision LTT", "section": "Word stress (Which main stress is placed differently?)", "q": "1. A. enjoy   B. flavour   C. popular", "opts": ["enjoy", "flavour", "popular"], "ans": 0},
    {"part": "Revision LTT", "section": "Word stress (Which main stress is placed differently?)", "q": "2. A. puppet   B. perform   C. volunteer", "opts": ["puppet", "perform", "volunteer"], "ans": 0},
    {"part": "Revision LTT", "section": "Word stress (Which main stress is placed differently?)", "q": "3. A. donate   B. provide   C. homeless", "opts": ["donate", "provide", "homeless"], "ans": 2},
    {"part": "Revision LTT", "section": "Word stress (Which main stress is placed differently?)", "q": "4. A. community   B. service   C. volunteer", "opts": ["community", "service", "volunteer"], "ans": 1},

    {"part": "Revision LTT", "section": "Pronunciation (Which underlined part is pronounced differently?)", "q": "5. A. cooked   B. helped   C. collected", "opts": ["cooked", "helped", "collected"], "ans": 2},
    {"part": "Revision LTT", "section": "Pronunciation (Which underlined part is pronounced differently?)", "q": "6. A. developed   B. planted   C. needed", "opts": ["developed", "planted", "needed"], "ans": 0},
    {"part": "Revision LTT", "section": "Pronunciation (Which underlined part is pronounced differently?)", "q": "7. A. learn   B. early   C. hear", "opts": ["learn", "early", "hear"], "ans": 2},
    {"part": "Revision LTT", "section": "Pronunciation (Which underlined part is pronounced differently?)", "q": "8. A. yoga   B. amazing   C. donate", "opts": ["yoga", "amazing", "donate"], "ans": 2, "review": True},

    {"part": "Revision LTT", "section": "Choose the best answer", "q": "9. Last year, Linh participated in .......... books and clothes.", "opts": ["making", "donating", "doing"], "ans": 1},
    {"part": "Revision LTT", "section": "Choose the best answer", "q": "10. Mozart was one of the most famous .......... of classical music.", "opts": ["actors", "composers", "artists"], "ans": 1},
    {"part": "Revision LTT", "section": "Choose the best answer", "q": "11. What musical .......... can he play? – He plays the drum.", "opts": ["instruments", "tools", "devices"], "ans": 0},
    {"part": "Revision LTT", "section": "Choose the best answer", "q": "12. Don’t eat that type of fish: you may have a/an ..........", "opts": ["sick", "allergy", "sore"], "ans": 1},
    {"part": "Revision LTT", "section": "Choose the best answer", "q": "13. Nam wants to lose weight, .......... he began jogging last Sunday.", "opts": ["and", "but", "so"], "ans": 2},
    {"part": "Revision LTT", "section": "Choose the best answer", "q": "14. I’m .......... on weight.", "opts": ["putting", "cutting", "setting"], "ans": 0},
    {"part": "Revision LTT", "section": "Choose the best answer", "q": "15. .......... kilos of chicken do you want?", "opts": ["How many", "How much", "How often"], "ans": 0},
    {"part": "Revision LTT", "section": "Choose the best answer", "q": "16. Linh is very busy, as she has .......... homework.", "opts": ["some", "lots of", "a"], "ans": 1},
    {"part": "Revision LTT", "section": "Choose the best answer", "q": "17. In England, schools usually start .......... 9 a.m.", "opts": ["on", "at", "in"], "ans": 1},
    {"part": "Revision LTT", "section": "Choose the best answer", "q": "18. Watching too much television is not good .......... your eyes.", "opts": ["for", "at", "with"], "ans": 0},
    {"part": "Revision LTT", "section": "Choose the best answer", "q": "19. My brother’s taste in art is quite different .......... mine.", "opts": ["as", "to", "from"], "ans": 2},
    {"part": "Revision LTT", "section": "Choose the best answer", "q": "20. This painting is prettier, but it is not .......... as the other one.", "opts": ["as expensive than", "as expensive", "much expensive"], "ans": 1},
    {"part": "Revision LTT", "section": "Choose the best answer", "q": "21. Ngoc hates .......... fast food because it’s not good for her health.", "opts": ["ate", "eating", "eat"], "ans": 1},
    {"part": "Revision LTT", "section": "Choose the best answer", "q": "22. Yesterday, we .......... bottles around and recycled them.", "opts": ["picked up", "pick up", "are picking up"], "ans": 0},
    {"part": "Revision LTT", "section": "Choose the best answer", "q": "23. You shouldn’t .......... in dim light.", "opts": ["read", "reading", "to read"], "ans": 0},
    {"part": "Revision LTT", "section": "Choose the best answer", "q": "24. We .......... to this nursing home every week.", "opts": ["come", "coming", "came"], "ans": 0},
    {"part": "Revision LTT", "section": "Choose the best answer", "q": "25. .......... water should I put into the glass?", "opts": ["How much", "How", "How many"], "ans": 0},
    {"part": "Revision LTT", "section": "Choose the best answer", "q": "26. How many .......... do you eat every day?", "opts": ["orange", "apples", "banana"], "ans": 1},

    # ======================== REVISION 1 ========================
    {"part": "Revision 1", "section": "I. Choose the best answer", "q": "1. Which word has a different sound in the underlined part?", "opts": ["needed", "planted", "watched"], "ans": 2},
    {"part": "Revision 1", "section": "I. Choose the best answer", "q": "2. Choose the word whose main stress is placed differently from the others.", "opts": ["perform", "painting", "concert"], "ans": 0},
    {"part": "Revision 1", "section": "I. Choose the best answer", "q": "3. My sister likes __________ to pop music.", "opts": ["listen", "listens", "listening"], "ans": 2},
    {"part": "Revision 1", "section": "I. Choose the best answer", "q": "4. My favourite musical instrument is the __________.", "opts": ["guitar", "painting", "photograph"], "ans": 0},
    {"part": "Revision 1", "section": "I. Choose the best answer", "q": "5. The famous singer's newest album is not as __________ her old one.", "opts": ["expensive", "more expensive", "expensive as"], "ans": 2},
    {"part": "Revision 1", "section": "I. Choose the best answer", "q": "6. They often __________ meals for homeless people.", "opts": ["provide", "provides", "provided"], "ans": 0},
    {"part": "Revision 1", "section": "I. Choose the best answer", "q": "7. Van Cao was a great Vietnamese __________.", "opts": ["singer", "scientist", "composer"], "ans": 2},
    {"part": "Revision 1", "section": "I. Choose the best answer", "q": "8. Last Sunday, Andy and his friends __________ at a soup kitchen.", "opts": ["volunteer", "volunteered", "volunteering"], "ans": 1},
    {"part": "Revision 1", "section": "I. Choose the best answer", "q": "9. There aren't __________ bananas on the table.", "opts": ["any", "an", "some"], "ans": 0},
    {"part": "Revision 1", "section": "I. Choose the best answer", "q": "10. Liz: I am afraid that I am putting on weight. - Tony: __________.", "opts": ["Wash your hands more", "Eat less junk food", "Sleep more"], "ans": 1},

    {
        "part": "Revision 1",
        "section": "II. Read the passage and choose the best option (A, B, C or D) to fill in each blank",
        "passage": (
            "My name is Peter. I have many hobbies. I enjoy **(1) __________** photos and playing sports. "
            "I usually go cycling with my friends at the weekend. I think cycling is good **(2) __________** my health. "
            "I also love listening to music because it helps me relax.\n\n"
            "Last Sunday, my classmates and I took part in a volunteer activity. We **(3) __________** old books and clothes for poor children. "
            "Then we cleaned the schoolyard. We felt tired **(4) __________** happy after the activity. "
            "Next month, we will organize a music show at our school to raise money for **(5) __________**."
        ),
        "q": "Blank (1): I enjoy (1) __________ photos and playing sports.",
        "opts": ["taking", "take", "takes", "took"],
        "ans": 0,
    },
    {"part": "Revision 1", "section": "II. Read the passage and choose the best option (A, B, C or D) to fill in each blank", "q": "Blank (2): I think cycling is good (2) __________ my health.", "opts": ["on", "for", "at", "with"], "ans": 1},
    {"part": "Revision 1", "section": "II. Read the passage and choose the best option (A, B, C or D) to fill in each blank", "q": "Blank (3): We (3) __________ old books and clothes for poor children.", "opts": ["collect", "collected", "collecting", "collects"], "ans": 1},
    {"part": "Revision 1", "section": "II. Read the passage and choose the best option (A, B, C or D) to fill in each blank", "q": "Blank (4): We felt tired (4) __________ happy after the activity.", "opts": ["but", "so", "or", "because"], "ans": 0},
    {"part": "Revision 1", "section": "II. Read the passage and choose the best option (A, B, C or D) to fill in each blank", "q": "Blank (5): ...to raise money for (5) __________.", "opts": ["homework", "exercise", "entertainment", "charity"], "ans": 3},

    # ======================== REVISION 2 ========================
    {"part": "Revision 2", "section": "I. Choose the best answer", "q": "1. We __________ vegetables for a nursing home last Sunday.", "opts": ["growing", "grow", "grew"], "ans": 2},
    {"part": "Revision 2", "section": "I. Choose the best answer", "q": "2. The guitar, piano, and drum are popular kinds of __________.", "opts": ["musical instruments", "portraits", "landscapes"], "ans": 0},
    {"part": "Revision 2", "section": "I. Choose the best answer", "q": "3. To protect our skin from bad condition, we need to use __________.", "opts": ["eye drops", "lip balm", "sun cream"], "ans": 2},
    {"part": "Revision 2", "section": "I. Choose the best answer", "q": "4. We haven't got __________ rice left for breakfast.", "opts": ["any", "lot of", "some"], "ans": 0},
    {"part": "Revision 2", "section": "I. Choose the best answer", "q": "5. This painting is prettier, but it is not __________ as the other one.", "opts": ["as expensive than", "more expensive", "as expensive"], "ans": 2},
    {"part": "Revision 2", "section": "I. Choose the best answer", "q": "6. We have __________ rice and fish for lunch.", "opts": ["some", "any", "a"], "ans": 0},
    {"part": "Revision 2", "section": "I. Choose the best answer", "q": "7. I don't think my grandma cooked this dish. The taste is so __________ from her usual recipe.", "opts": ["as", "same", "different"], "ans": 2},
    {"part": "Revision 2", "section": "I. Choose the best answer", "q": "8. Nam: “Which do you prefer, pop or folk music?” - Minh: “__________”", "opts": ["It is very interesting.", "Sounds great!", "I prefer pop music."], "ans": 2},
    {"part": "Revision 2", "section": "I. Choose the best answer", "q": "9. Which word has a different sound in the underlined part?", "opts": ["liked", "avoided", "collected"], "ans": 0},
    {"part": "Revision 2", "section": "I. Choose the best answer", "q": "10. Choose the word whose main stress is placed differently from the others.", "opts": ["donate", "pepper", "collect"], "ans": 1},

    {
        "part": "Revision 2",
        "section": "II. Read the passage and choose the best answer (A, B, C or D)",
        "passage": (
            "My name is Nam. I love music very much. I can play the guitar, and I often practise it after school. "
            "My favourite kind of music is pop music because it is exciting and easy to listen to. "
            "At weekends, I sometimes go to music clubs with my friends.\n\n"
            "Besides music, I also enjoy painting. Last month, my school organized an art exhibition. "
            "Many students showed their pictures there. I displayed a painting of my village. "
            "My teachers and friends liked it very much. I felt very happy and proud."
        ),
        "q": "1. What is the passage mainly about?",
        "opts": ["Nam's favourite school subjects.", "Nam's hobbies and interests.", "Nam's school activities.", "Nam's friends and teachers."],
        "ans": 1,
    },
    {"part": "Revision 2", "section": "II. Read the passage and choose the best answer (A, B, C or D)", "q": "2. What musical instrument can Nam play?", "opts": ["The piano", "The violin", "The guitar", "The drums"], "ans": 2},
    {"part": "Revision 2", "section": "II. Read the passage and choose the best answer (A, B, C or D)", "q": "3. When does Nam often practise playing the guitar?", "opts": ["After school", "In the morning", "At lunchtime", "In the afternoon"], "ans": 0},
    {"part": "Revision 2", "section": "II. Read the passage and choose the best answer (A, B, C or D)", "q": "4. Why does Nam like pop music?", "opts": ["Because it is traditional and relaxing.", "Because it is exciting and easy to listen to.", "Because his friends like it.", "Because it is popular at school."], "ans": 1},
    {"part": "Revision 2", "section": "II. Read the passage and choose the best answer (A, B, C or D)", "q": "5. How did Nam feel about the exhibition?", "opts": ["Sad and bored.", "Surprised and confused.", "Happy and proud.", "Angry and tired."], "ans": 2},

    # ======================== REVISION 3 ========================
    {"part": "Revision 3", "section": "I. Choose the best answer", "q": "1. How __________ eggs do you need? 10 eggs, please.", "opts": ["many", "much", "any"], "ans": 0},
    {"part": "Revision 3", "section": "I. Choose the best answer", "q": "2. My brother __________ a new model every month.", "opts": ["make", "makes", "made"], "ans": 1},
    {"part": "Revision 3", "section": "I. Choose the best answer", "q": "3. Last Sunday, students in our school __________ litter around the local park to make it cleaner.", "opts": ["picked up", "gave up", "looked up"], "ans": 0},
    {"part": "Revision 3", "section": "I. Choose the best answer", "q": "4. The eel soup that your mother has just cooked tastes very __________.", "opts": ["delicious", "best", "healthy"], "ans": 0},
    {"part": "Revision 3", "section": "I. Choose the best answer", "q": "5. How __________ rice do you need?", "opts": ["many", "much", "often"], "ans": 1},
    {"part": "Revision 3", "section": "I. Choose the best answer", "q": "6. My father likes coffee with __________ sugar.", "opts": ["lots of", "an", "a"], "ans": 0},
    {"part": "Revision 3", "section": "I. Choose the best answer", "q": "7. The students will __________ a traditional folk dance at the school festival tomorrow.", "opts": ["originate", "paint", "perform"], "ans": 2},
    {"part": "Revision 3", "section": "I. Choose the best answer", "q": "8. I don't think my grandma cooked this dish. The taste is so __________ from her usual recipe.", "opts": ["as", "same", "different"], "ans": 2},
    {"part": "Revision 3", "section": "I. Choose the best answer", "q": "9. Which word has a different sound in the underlined part?", "opts": ["started", "washed", "decided"], "ans": 1},
    {"part": "Revision 3", "section": "I. Choose the best answer", "q": "10. Choose the word whose main stress is placed differently from the others.", "opts": ["concert", "puppet", "collect"], "ans": 2},

    {
        "part": "Revision 3",
        "section": "II. Read the passage and choose the best option (A, B, C or D) to fill in each blank",
        "passage": (
            "Healthy eating is about feeling great and having more energy. If you choose the right foods, your healthy diet will be a tasty diet, too. "
            "You can still enjoy your favourite sweet and salty foods, but too much sugar and salt is bad **(1) __________** your body.\n\n"
            "Dairy products like milk, cheese, and yoghurt are great **(2) __________** they contain calcium and keep your teeth and bones healthy. "
            "You should choose low-fat dairy products. Meat, fish, eggs, beans, and nuts are important, too. "
            "They keep our bodies healthy and they **(3) __________** us energy to work and play.\n\n"
            "Fruit and vegetables are the most important part of a healthy diet. They are low in calories and full of **(4) __________**. "
            "Eat lots of fruit and vegetables with every meal, and as snacks during the day. "
            "Fruit and vegetables with darker colours have more vitamins. A healthy diet helps you **(5) __________** fit and active."
        ),
        "q": "Blank (1): ...too much sugar and salt is bad (1) __________ your body.",
        "opts": ["in", "to", "for", "with"],
        "ans": 2,
    },
    {"part": "Revision 3", "section": "II. Read the passage and choose the best option (A, B, C or D) to fill in each blank", "q": "Blank (2): Dairy products like milk, cheese, and yoghurt are great (2) __________ they contain calcium...", "opts": ["so", "but", "although", "because"], "ans": 3},
    {"part": "Revision 3", "section": "II. Read the passage and choose the best option (A, B, C or D) to fill in each blank", "q": "Blank (3): They keep our bodies healthy and they (3) __________ us energy to work and play.", "opts": ["to give", "give", "giving", "gave"], "ans": 1},
    {"part": "Revision 3", "section": "II. Read the passage and choose the best option (A, B, C or D) to fill in each blank", "q": "Blank (4): They are low in calories and full of (4) __________.", "opts": ["power", "vitamins", "water", "minerals"], "ans": 1},
    {"part": "Revision 3", "section": "II. Read the passage and choose the best option (A, B, C or D) to fill in each blank", "q": "Blank (5): A healthy diet helps you (5) __________ fit and active.", "opts": ["keep", "make", "do", "give"], "ans": 0},
]

WRITTEN = [
    # ======================== REVISION LTT - II. REWRITE ========================
    {
        "part": "Revision LTT",
        "section": "II. Complete the second sentence so that it has a similar meaning to the first sentence",
        "prompt": "1. Playing video games is not as good as exercising. → Exercising ................................ than playing video games.",
        "answers": [
            "Exercising is better than playing video games.",
            "Exercising is better than playing video.",
            "is better",
        ],
    },
    {
        "part": "Revision LTT",
        "section": "II. Complete the second sentence so that it has a similar meaning to the first sentence",
        "prompt": "2. Her picture is not like mine. → Her picture is ................................",
        "answers": [
            "Her picture is different from mine.",
            "different from mine",
        ],
    },
    {
        "part": "Revision LTT",
        "section": "II. Complete the second sentence so that it has a similar meaning to the first sentence",
        "prompt": "3. He loves making models of small cars and planes. → His hobby ................................",
        "answers": [
            "His hobby is making models of small cars and planes.",
            "is making models of small cars and planes",
        ],
    },
    {
        "part": "Revision LTT",
        "section": "II. Complete the second sentence so that it has a similar meaning to the first sentence",
        "prompt": "4. The Japanese work hard. The Japanese exercise regularly. → The Japanese ................................",
        "answers": [
            "The Japanese work hard and exercise regularly.",
            "The Japanese work hard and they exercise regularly.",
            "work hard and exercise regularly",
        ],
    },
    {
        "part": "Revision LTT",
        "section": "II. Complete the second sentence so that it has a similar meaning to the first sentence",
        "prompt": "5. City life is busy, but country life is peaceful. → City life isn’t as ................................",
        "answers": [
            "City life isn't as peaceful as country life.",
            "City life is not as peaceful as country life.",
            "peaceful as country life",
        ],
    },
    {
        "part": "Revision LTT",
        "section": "II. Complete the second sentence so that it has a similar meaning to the first sentence",
        "prompt": "6. Dave eats a lot of fruit and vegetables every day. His sister eats a lot of fruit and vegetables every day. → Dave and ................................",
        "answers": [
            "Dave and his sister eat a lot of fruit and vegetables every day.",
            "his sister eat a lot of fruit and vegetables every day",
        ],
    },
    {
        "part": "Revision LTT",
        "section": "II. Complete the second sentence so that it has a similar meaning to the first sentence",
        "prompt": "7. I think Hip Hop is more exciting than Jazz. (not as … as …) → I think Jazz ................................",
        "answers": [
            "I think Jazz is not as exciting as Hip Hop.",
            "I think Jazz isn't as exciting as Hip Hop.",
            "is not as exciting as Hip Hop",
            "isn't as exciting as Hip Hop",
        ],
    },
    {
        "part": "Revision LTT",
        "section": "II. Complete the second sentence so that it has a similar meaning to the first sentence",
        "prompt": "8. Jimmy isn’t interested in cooking. (dislike) → Jimmy ................................",
        "answers": [
            "Jimmy dislikes cooking.",
            "dislikes cooking",
        ],
    },
    {
        "part": "Revision LTT",
        "section": "II. Complete the second sentence so that it has a similar meaning to the first sentence",
        "prompt": "9. My mom likes to listen to music. → My mom enjoys ................................",
        "answers": [
            "My mom enjoys listening to music.",
            "listening to music",
        ],
    },
    {
        "part": "Revision LTT",
        "section": "II. Complete the second sentence so that it has a similar meaning to the first sentence",
        "prompt": "10. The red bicycle is more expensive than the black bicycle. (cheap) → The black bicycle ................................",
        "answers": [
            "The black bicycle is cheaper than the red bicycle.",
            "The black bicycle is cheaper than the red one.",
            "is cheaper than the red bicycle",
            "is cheaper than the red one",
        ],
    },
    {
        "part": "Revision LTT",
        "section": "II. Complete the second sentence so that it has a similar meaning to the first sentence",
        "prompt": "11. You are active, and your brother is active too. (Use simple sentence) → Both you and ................................",
        "answers": [
            "Both you and your brother are active.",
            "your brother are active",
        ],
    },
    {
        "part": "Revision LTT",
        "section": "II. Complete the second sentence so that it has a similar meaning to the first sentence",
        "prompt": "12. My mother read the health tips. My mother downloaded the health tips. (and) → My mother ................................",
        "answers": [
            "My mother read and downloaded the health tips.",
            "My mother read the health tips and downloaded them.",
            "read and downloaded the health tips",
            "read the health tips and downloaded them",
        ],
    },
    {
        "part": "Revision LTT",
        "section": "II. Complete the second sentence so that it has a similar meaning to the first sentence",
        "prompt": "13. Sue’s brother dislikes making models. → Sue’s brother doesn’t ................................",
        "answers": [
            "Sue's brother doesn't like making models.",
            "Sue's brother doesn't enjoy making models.",
            "like making models",
            "enjoy making models",
        ],
    },
    {
        "part": "Revision LTT",
        "section": "II. Complete the second sentence so that it has a similar meaning to the first sentence",
        "prompt": "14. I am taller than my sister. → My sister isn’t ................................",
        "answers": [
            "My sister isn't as tall as me.",
            "My sister isn't as tall as I am.",
            "My sister is not as tall as me.",
            "My sister is not as tall as I am.",
            "as tall as me",
            "as tall as I am",
        ],
    },
    {
        "part": "Revision LTT",
        "section": "II. Complete the second sentence so that it has a similar meaning to the first sentence",
        "prompt": "15. My parents were very happy because I passed my exam. (so) → I passed ................................",
        "answers": [
            "I passed my exam, so my parents were very happy.",
            "I passed my exam so my parents were very happy.",
            "my exam, so my parents were very happy",
            "my exam so my parents were very happy",
        ],
    },

    # ======================== REVISION 1 - III. ARRANGE ========================
    {
        "part": "Revision 1",
        "section": "III. Arrange these words/ phrases into meaningful sentences",
        "prompt": "1. donated clothes / She / last month. / to homeless children /",
        "answers": ["She donated clothes to homeless children last month."],
    },
    {
        "part": "Revision 1",
        "section": "III. Arrange these words/ phrases into meaningful sentences",
        "prompt": "2. some / There is / water / the bottles. / in /",
        "answers": ["There is some water in the bottles."],
    },
    {
        "part": "Revision 1",
        "section": "III. Arrange these words/ phrases into meaningful sentences",
        "prompt": "3. enjoys / My brother / to / classical music. / listening /",
        "answers": ["My brother enjoys listening to classical music."],
    },
    {
        "part": "Revision 1",
        "section": "III. Arrange these words/ phrases into meaningful sentences",
        "prompt": "4. should / You / junk food / eat / less / . /",
        "answers": ["You should eat less junk food."],
    },
    {
        "part": "Revision 1",
        "section": "III. Arrange these words/ phrases into meaningful sentences",
        "prompt": "5. as interesting as / The comedies / action films. / are not /",
        "answers": [
            "The comedies are not as interesting as action films.",
            "The comedies aren't as interesting as action films.",
        ],
    },

    # ======================== REVISION 2 - III. ARRANGE ========================
    {
        "part": "Revision 2",
        "section": "III. Arrange these words/ phrases into meaningful sentences",
        "prompt": "1. stamps / Her favourite hobby / collecting / is / . /",
        "answers": ["Her favourite hobby is collecting stamps."],
    },
    {
        "part": "Revision 2",
        "section": "III. Arrange these words/ phrases into meaningful sentences",
        "prompt": "2. should / You / every day / enough water / drink / . /",
        "answers": ["You should drink enough water every day."],
    },
    {
        "part": "Revision 2",
        "section": "III. Arrange these words/ phrases into meaningful sentences",
        "prompt": "3. milk / do you / drink / How much / every day / ? /",
        "answers": ["How much milk do you drink every day?"],
    },
    {
        "part": "Revision 2",
        "section": "III. Arrange these words/ phrases into meaningful sentences",
        "prompt": "4. This film / the original story / as interesting as / is not / . /",
        "answers": [
            "This film is not as interesting as the original story.",
            "This film isn't as interesting as the original story.",
        ],
    },
    {
        "part": "Revision 2",
        "section": "III. Arrange these words/ phrases into meaningful sentences",
        "prompt": "5. There aren't / the fridge / any apples / in / . /",
        "answers": [
            "There aren't any apples in the fridge.",
            "There are not any apples in the fridge.",
        ],
    },

    # ======================== REVISION 3 - III. ARRANGE ========================
    {
        "part": "Revision 3",
        "section": "III. Arrange these words/ phrases into meaningful sentences",
        "prompt": "1. for your health / Soft drink / not good / are / . /",
        "answers": [
            "Soft drinks are not good for your health.",
            "Soft drink are not good for your health.",
            "Soft drinks aren't good for your health.",
        ],
    },
    {
        "part": "Revision 3",
        "section": "III. Arrange these words/ phrases into meaningful sentences",
        "prompt": "2. some apple juice / the glass / There are / in / . /",
        "answers": [
            "There is some apple juice in the glass.",
            "There are some apple juice in the glass.",
        ],
    },
    {
        "part": "Revision 3",
        "section": "III. Arrange these words/ phrases into meaningful sentences",
        "prompt": "3. likes / She / pop music / listening to / . /",
        "answers": ["She likes listening to pop music."],
    },
    {
        "part": "Revision 3",
        "section": "III. Arrange these words/ phrases into meaningful sentences",
        "prompt": "4. visited / They / an art gallery / last weekend / . /",
        "answers": ["They visited an art gallery last weekend."],
    },
    {
        "part": "Revision 3",
        "section": "III. Arrange these words/ phrases into meaningful sentences",
        "prompt": "5. is / This portrait / like / the original painting / . /",
        "answers": ["This portrait is like the original painting."],
    },
]

HEADERS = [
    "timestamp_vietnam", "attempt_id", "student_name", "class_name",
    "mcq_correct", "mcq_total", "written_correct", "written_total",
    "total_correct", "total_questions", "percent", "mcq_answers_json",
    "written_answers_json", "review_flags"
]

def normalize_answer(value):
    value = unicodedata.normalize("NFKC", value or "").lower().strip()
    value = value.replace("’", "'")
    value = re.sub(r"[.!?;,]+", "", value)
    value = re.sub(r"\s+", " ", value)
    return value

def save_to_supabase(record):
    """Save one attempt to Supabase when its URL and key are configured."""
    if "SUPABASE_URL" not in st.secrets or "SUPABASE_KEY" not in st.secrets:
        return False, "Supabase chưa được cấu hình trong Streamlit Secrets."

    from supabase import create_client

    url = st.secrets["SUPABASE_URL"]
    key = st.secrets["SUPABASE_KEY"]
    client = create_client(url, key)
    client.table("english7_results").insert(record).execute()
    return True, "Supabase"

def save_local_csv(record):
    path = "ket_qua_english7.csv"
    new_df = pd.DataFrame([record])
    if os.path.exists(path):
        try:
            old_df = pd.read_csv(path)
            pd.concat([old_df, new_df], ignore_index=True).to_csv(path, index=False, encoding="utf-8-sig")
        except Exception:
            new_df.to_csv(path, index=False, encoding="utf-8-sig")
    else:
        new_df.to_csv(path, index=False, encoding="utf-8-sig")

st.title("📘 ENGLISH 7 – FIRST TERM FINAL TEST REVISION")
st.write("Ôn tập trực tuyến (Đề cương Học kỳ 1) • Chấm điểm tự động • Lưu từng lượt làm")

with st.sidebar:
    st.header("Thông tin học sinh")
    student_name = st.text_input("Họ và tên", placeholder="Nhập họ tên")
    class_name = st.text_input("Lớp", placeholder="Ví dụ: 7/1")
    st.divider()
    st.subheader("Chọn phần ôn tập")
    part_options = ["Tất cả (Full đề)", "Revision LTT", "Revision 1", "Revision 2", "Revision 3"]
    selected_part = st.selectbox("Phạm vi làm bài:", part_options)
    st.divider()
    st.caption("Em có thể làm bài nhiều lần. Mỗi lần nộp sẽ được ghi thành một lượt riêng.")

filtered_mcq = [q for q in MCQ if selected_part == "Tất cả (Full đề)" or q["part"] == selected_part]
filtered_written = [q for q in WRITTEN if selected_part == "Tất cả (Full đề)" or q["part"] == selected_part]

st.info(f"Phạm vi đang chọn: **{selected_part}** — Gồm **{len(filtered_mcq)} câu trắc nghiệm** và **{len(filtered_written)} câu viết**. Hãy đọc kỹ câu hỏi trước khi nộp bài.")

with st.form("english7_full_test", clear_on_submit=False):
    st.header("PHẦN A – TRẮC NGHIỆM")
    st.caption("Mỗi câu đúng được 1 điểm. Chưa chọn đáp án thì câu đó được tính 0 điểm.")
    mcq_responses = {}
    current_part = None
    current_section = None
    for i, item in enumerate(filtered_mcq):
        if item["part"] != current_part:
            current_part = item["part"]
            st.subheader(current_part)
            current_section = None
        if item["section"] != current_section:
            current_section = item["section"]
            st.markdown(f"**{current_section}**")
        if "passage" in item:
            st.info(item["passage"])
        labels = ["A", "B", "C", "D"]
        choices = [f"{labels[j]}. {opt}" for j, opt in enumerate(item["opts"])]
        mcq_responses[str(i + 1)] = st.radio(
            f"Câu {i + 1}. {item['q']}",
            choices,
            index=None,
            key=f"mcq_{selected_part}_{i}",
            label_visibility="visible",
        )

    st.divider()
    st.header("PHẦN B – VIẾT CÂU")
    st.caption("Mỗi câu đúng hoàn toàn được 1 điểm. Hệ thống so khớp với đáp án mẫu; câu diễn đạt khác có thể cần giáo viên xem lại.")
    written_responses = {}
    current_part = None
    current_section = None
    for i, item in enumerate(filtered_written):
        if item["part"] != current_part:
            current_part = item["part"]
            st.subheader(current_part)
            current_section = None
        if item["section"] != current_section:
            current_section = item["section"]
            st.markdown(f"**{current_section}**")
        st.markdown(f"**Câu {i + 1}.** `{item['prompt']}`")
        written_responses[str(i + 1)] = st.text_input(
            "Viết câu hoàn chỉnh",
            key=f"written_{selected_part}_{i}",
            placeholder="Nhập câu trả lời",
        )

    submitted = st.form_submit_button("NỘP BÀI VÀ CHẤM ĐIỂM", type="primary", use_container_width=True)

if submitted:
    if not student_name.strip() or not class_name.strip():
        st.error("Em cần nhập họ tên và lớp ở thanh bên trước khi nộp bài. Các câu trả lời vẫn còn trên màn hình; hãy nhập thông tin rồi nộp lại.")
    else:
        mcq_score = 0
        mcq_review = []
        for i, item in enumerate(filtered_mcq):
            selected = mcq_responses.get(str(i + 1))
            correct_label = ["A", "B", "C", "D"][item["ans"]]
            correct_text = f"{correct_label}. {item['opts'][item['ans']]}"
            is_correct = selected == correct_text
            mcq_score += int(is_correct)
            mcq_review.append({
                "number": i + 1,
                "part": item["part"],
                "question": item["q"],
                "selected": selected or "Chưa trả lời",
                "correct": correct_text,
                "is_correct": is_correct,
                "review": bool(item.get("review", False)),
            })

        written_score = 0
        written_review = []
        for i, item in enumerate(filtered_written):
            response = written_responses.get(str(i + 1), "")
            accepted = {normalize_answer(a) for a in item["answers"]}
            is_correct = normalize_answer(response) in accepted
            written_score += int(is_correct)
            written_review.append({
                "number": i + 1,
                "part": item["part"],
                "prompt": item["prompt"],
                "response": response,
                "accepted": item["answers"][0],
                "is_correct": is_correct,
            })

        total_correct = mcq_score + written_score
        total_questions = len(filtered_mcq) + len(filtered_written)
        percent = round(total_correct / total_questions * 100, 2) if total_questions else 0.0
        attempt_id = str(uuid.uuid4())[:8].upper()
        now = datetime.now(ZoneInfo("Asia/Ho_Chi_Minh")).strftime("%Y-%m-%d %H:%M:%S")
        review_flags = f"Phạm vi: {selected_part}"
        if any(x.get("review") for x in mcq_review):
            review_flags += " | Câu phát âm (yoga/amazing/donate) cần rà soát gạch chân trong đề gốc"

        record = {
            "timestamp_vietnam": now,
            "attempt_id": attempt_id,
            "student_name": student_name.strip(),
            "class_name": class_name.strip(),
            "mcq_correct": mcq_score,
            "mcq_total": len(filtered_mcq),
            "written_correct": written_score,
            "written_total": len(filtered_written),
            "total_correct": total_correct,
            "total_questions": total_questions,
            "percent": percent,
            "mcq_answers_json": json.dumps(mcq_responses, ensure_ascii=False),
            "written_answers_json": json.dumps(written_responses, ensure_ascii=False),
            "review_flags": review_flags,
        }
        st.session_state["last_result"] = {
            "record": record,
            "mcq_review": mcq_review,
            "written_review": written_review,
        }

        saved_to_database = False
        database_message = ""
        try:
            saved_to_database, database_message = save_to_supabase(record)
        except Exception as exc:
            database_message = f"Không thể ghi vào cơ sở dữ liệu Supabase: {exc}"

        if saved_to_database:
            st.session_state["save_status"] = ("success", "Đã lưu lượt làm vào cơ sở dữ liệu trực tuyến.")
        else:
            try:
                save_local_csv(record)
                st.session_state["save_status"] = ("warning", f"{database_message} Đã lưu dự phòng vào tệp CSV của ứng dụng. Trên Streamlit Cloud, CSV không bảo đảm tồn tại sau khi ứng dụng khởi động lại.")
            except Exception as exc:
                st.session_state["save_status"] = ("error", f"{database_message} Đồng thời không lưu được CSV dự phòng: {exc}")

if "last_result" in st.session_state:
    result = st.session_state["last_result"]
    record = result["record"]
    st.divider()
    st.header("📊 KẾT QUẢ BÀI LÀM")
    c1, c2, c3 = st.columns(3)
    c1.metric("Trắc nghiệm", f"{record['mcq_correct']}/{record['mcq_total']}")
    c2.metric("Viết câu", f"{record['written_correct']}/{record['written_total']}")
    c3.metric("Tổng điểm", f"{record['total_correct']}/{record['total_questions']}", f"{record['percent']}%")
    st.write(f"**Học sinh:** {record['student_name']}  ·  **Lớp:** {record['class_name']}")
    st.write(f"**Mã lượt làm:** {record['attempt_id']}  ·  **Thời gian:** {record['timestamp_vietnam']}  ·  **{record['review_flags']}**")
    status_kind, status_text = st.session_state.get("save_status", ("warning", "Chưa xác định trạng thái lưu."))
    if status_kind == "success":
        st.success(status_text)
    elif status_kind == "error":
        st.error(status_text)
    else:
        st.warning(status_text)

    with st.expander("Xem đáp án trắc nghiệm"):
        for item in result["mcq_review"]:
            symbol = "✅" if item["is_correct"] else "❌"
            st.markdown(f"{symbol} **[{item['part']}] Câu {item['number']}.** {item['question']}")
            st.write(f"Em chọn: {item['selected']}  |  Đáp án mẫu: {item['correct']}")
            if item["review"]:
                st.caption("Lưu ý: cần kiểm tra phần gạch chân trong bản Word gốc để xác nhận đáp án câu phát âm này.")

    with st.expander("Xem đáp án phần viết"):
        for item in result["written_review"]:
            symbol = "✅" if item["is_correct"] else "❌"
            st.markdown(f"{symbol} **[{item['part']}] Câu {item['number']}.** {item['prompt']}")
            st.write(f"Em trả lời: {item['response'] or 'Chưa trả lời'}")
            if not item["is_correct"]:
                st.write(f"Đáp án tham khảo: {item['accepted']}")

    st.caption("Muốn làm lại, em có thể chỉnh sửa câu trả lời phía trên rồi nhấn NỘP BÀI VÀ CHẤM ĐIỂM lần nữa. Mỗi lần nộp được lưu thành một lượt riêng.")

with st.expander("Hướng dẫn dành cho giáo viên: cấu hình cơ sở dữ liệu"):
    st.markdown("""
Ứng dụng lưu từng lượt làm vào bảng `english7_results` trên Supabase. Làm theo hướng dẫn trong file `README.md` và chạy câu lệnh SQL trong file `supabase_setup.sql` một lần trong SQL Editor của Supabase. Sau đó nhập `SUPABASE_URL` và `SUPABASE_KEY` vào **Streamlit Community Cloud → App settings → Secrets**.

Không đưa khóa bí mật lên GitHub hoặc chia sẻ khóa này cho học sinh.
""")

st.caption("Ứng dụng ôn tập Học kỳ 1 dựa trên tracnghiem7.docx. Giáo viên nên rà soát đáp án trước khi dùng chính thức.")
