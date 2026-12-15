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
    page_title="English 6 – Revision Test",
    page_icon="📘",
    layout="wide",
)

# ---------------------------------------------------------------------
# QUESTION BANK transcribed from tracnghiem6.docx (Revision 1, 2, 3).
# Correct answers are indexed from 0 (A=0, B=1, C=2).
# ---------------------------------------------------------------------
MCQ = [
    # ======================== REVISION 1 ========================
    {"part": "Revision 1", "section": "I. Choose the best answer A, B, or C", "q": "Question 1. Choose the word whose underlined part is pronounced differently: sit / time / big.", "opts": ["sit", "time", "big"], "ans": 1},
    {"part": "Revision 1", "section": "I. Choose the best answer A, B, or C", "q": "Question 2. Choose the word that has a different stress pattern from the others.", "opts": ["temple", "exciting", "pagoda"], "ans": 0},
    {"part": "Revision 1", "section": "I. Choose the best answer A, B, or C", "q": "Question 3. My father usually __________ to work by car, but today he is taking the bus.", "opts": ["go", "went", "goes"], "ans": 2},
    {"part": "Revision 1", "section": "I. Choose the best answer A, B, or C", "q": "Question 4. My house is __________ than your house.", "opts": ["smaller", "more small", "smallest"], "ans": 0},
    {"part": "Revision 1", "section": "I. Choose the best answer A, B, or C", "q": "Question 5. My English test result is __________ than yours.", "opts": ["gooder", "better", "best"], "ans": 1},
    {"part": "Revision 1", "section": "I. Choose the best answer A, B, or C", "q": "Question 6. How __________ rice does she need for the party?", "opts": ["many", "any", "much"], "ans": 2},
    {"part": "Revision 1", "section": "I. Choose the best answer A, B, or C", "q": "Question 7. My mother is __________ teacher at a secondary school in Vĩnh Long.", "opts": ["a", "an", "the"], "ans": 0},
    {"part": "Revision 1", "section": "I. Choose the best answer A, B, or C", "q": "Question 8. You should always bring a __________ so you can see things in the dark.", "opts": ["sleeping bag", "compass", "torch"], "ans": 2},
    {"part": "Revision 1", "section": "I. Choose the best answer A, B, or C", "q": "Question 9. You __________ run in the school library because it is a quiet place.", "opts": ["mustn't", "must", "must not to"], "ans": 0},
    {"part": "Revision 1", "section": "I. Choose the best answer A, B, or C", "q": 'Question 10. Tu: "Excuse me, could you tell me the way to the nearest post office?" - Mai: "______________________________"', "opts": ["Yes, I love sending letters.", "Go straight ahead, then turn left.", "The post office is very modern."], "ans": 1},

    {
        "part": "Revision 1",
        "section": "II. Read the passage and choose the best answer (A, B, or C) to fill in each blank",
        "passage": (
            "My name is Minh. I live in a peaceful town. My neighbourhood is very friendly and convenient. "
            "There is a big **(1) __________** near my house where my family buys fresh vegetables, meat, and fruit every morning. "
            "Opposite the market, there is a quiet **(2) __________** with many interesting books. "
            "To get to my school, I walk along Nguyen Hue Street and turn left at the **(3) __________** lights. "
            "My school is quite old, so it is **(4) __________** than the new shopping centre in the town. "
            "On weekends, my friends and I usually meet at the park to play badminton. "
            "I really love my neighbourhood because everything I need is **(5) __________** my house."
        ),
        "q": "Blank (1): There is a big (1) __________ near my house where my family buys fresh vegetables...",
        "opts": ["supermarket", "square", "temple"],
        "ans": 0,
    },
    {"part": "Revision 1", "section": "II. Read the passage and choose the best answer (A, B, or C) to fill in each blank", "q": "Blank (2): Opposite the market, there is a quiet (2) __________ with many interesting books.", "opts": ["art gallery", "library", "railway station"], "ans": 1},
    {"part": "Revision 1", "section": "II. Read the passage and choose the best answer (A, B, or C) to fill in each blank", "q": "Blank (3): ...I walk along Nguyen Hue Street and turn left at the (3) __________ lights.", "opts": ["traffic", "street", "light"], "ans": 0},
    {"part": "Revision 1", "section": "II. Read the passage and choose the best answer (A, B, or C) to fill in each blank", "q": "Blank (4): My school is quite old, so it is (4) __________ than the new shopping centre in the town.", "opts": ["old", "older", "more old"], "ans": 1},
    {"part": "Revision 1", "section": "II. Read the passage and choose the best answer (A, B, or C) to fill in each blank", "q": "Blank (5): ...because everything I need is (5) __________ my house.", "opts": ["between", "next", "near"], "ans": 2},

    # ======================== REVISION 2 ========================
    {"part": "Revision 2", "section": "I. Choose the best answer A, B, or C", "q": "Question 1: Find the word whose underlined part differs from the other three: city / cave / countryside.", "opts": ["city", "cave", "countryside"], "ans": 0},
    {"part": "Revision 2", "section": "I. Choose the best answer A, B, or C", "q": "Question 2: Find the word that differs from the other three in the position of primary stress.", "opts": ["peaceful", "modern", "exciting"], "ans": 2},
    {"part": "Revision 2", "section": "I. Choose the best answer A, B, or C", "q": "Question 3: Nam __________ books in the library at the moment.", "opts": ["reads", "is reading", "are reading"], "ans": 1},
    {"part": "Revision 2", "section": "I. Choose the best answer A, B, or C", "q": "Question 4: Life in a big city is __________ than life in the countryside.", "opts": ["noisier", "more noisy", "noisy"], "ans": 0},
    {"part": "Revision 2", "section": "I. Choose the best answer A, B, or C", "q": "Question 5: __________ water do we need to take on our trip to the island?", "opts": ["How much", "How many", "How often"], "ans": 0},
    {"part": "Revision 2", "section": "I. Choose the best answer A, B, or C", "q": "Question 6: Don't forget to pack __________ umbrella because it might rain in the mountains.", "opts": ["a", "an", "some"], "ans": 1},
    {"part": "Revision 2", "section": "I. Choose the best answer A, B, or C", "q": "Question 7: We should bring some __________ and bottled water when exploring the forest.", "opts": ["rock", "island", "sunscreen"], "ans": 2},
    {"part": "Revision 2", "section": "I. Choose the best answer A, B, or C", "q": "Question 8: Let's take the second turning on the left; I think we're __________.", "opts": ["lost", "charming", "sunny"], "ans": 0},
    {"part": "Revision 2", "section": "I. Choose the best answer A, B, or C", "q": "Question 9: Ha Long Bay is famous for its scenic islands, caves, and clear __________.", "opts": ["cathedral", "water", "railway station"], "ans": 1},
    {"part": "Revision 2", "section": "I. Choose the best answer A, B, or C", "q": 'Question 10: Lan: "What\'s that in the first picture?" - Minh: "______________________________"', "opts": ["It's a waterfall in Cao Bang.", "Turn left at the corner.", "I'm fine, thank you."], "ans": 0},

    {
        "part": "Revision 2",
        "section": "II. Read the passage and choose the best answer (A, B, or C) for each question",
        "passage": (
            "Ha Long Bay is one of the most famous natural wonders in Viet Nam. It is located in Quang Ninh Province, in the north of the country. "
            "The bay has thousands of large and small islands made of limestone. Visitors love coming here because the water is very clear and the scenery is amazing. "
            "Many tourists take a boat trip to explore the islands and visit beautiful caves like Sung Sot Cave. "
            "You can also go kayaking or enjoy delicious fresh seafood on the boat. It is a great place to relax."
        ),
        "q": "Question 1. What is the main idea of the passage?",
        "opts": ["How to cook fresh seafood in Quang Ninh.", "An introduction to Ha Long Bay and its activities.", "The history of Sung Sot Cave."],
        "ans": 1,
    },
    {"part": "Revision 2", "section": "II. Read the passage and choose the best answer (A, B, or C) for each question", "q": 'Question 2. The word "amazing" in the passage is closest in meaning to __________.', "opts": ["wonderful", "boring", "dangerous"], "ans": 0},
    {"part": "Revision 2", "section": "II. Read the passage and choose the best answer (A, B, or C) for each question", "q": "Question 3. Which of the following is NOT TRUE according to the passage?", "opts": ["Ha Long Bay is in the north of Viet Nam.", "There are only a few islands in Ha Long Bay.", "Tourists can visit caves by taking a boat trip."], "ans": 1},
    {"part": "Revision 2", "section": "II. Read the passage and choose the best answer (A, B, or C) for each question", "q": "Question 4. What are the islands in Ha Long Bay made of?", "opts": ["Sand", "Wood", "Limestone"], "ans": 2},
    {"part": "Revision 2", "section": "II. Read the passage and choose the best answer (A, B, or C) for each question", "q": "Question 5. What activities can visitors do in Ha Long Bay?", "opts": ["Go kayaking and eat seafood", "Go skiing and climb mountains", "Go camping and ride horses"], "ans": 0},

    # ======================== REVISION 3 ========================
    {"part": "Revision 3", "section": "I. Choose the best answer A, B, or C", "q": "Question 1: Which word has no final consonant sound: hat / bay / island?", "opts": ["hat", "bay", "island"], "ans": 1},
    {"part": "Revision 3", "section": "I. Choose the best answer A, B, or C", "q": "Question 2: Choose the word that has a different stress pattern from the others.", "opts": ["noisy", "famous", "amazing"], "ans": 2},
    {"part": "Revision 3", "section": "I. Choose the best answer A, B, or C", "q": "Question 3: This is __________ new school bag. It is blue and very light.", "opts": ["Nam", "Nam's", "Nams'"], "ans": 1},
    {"part": "Revision 3", "section": "I. Choose the best answer A, B, or C", "q": "Question 4: Playing sports is __________ for your health than playing video games all day.", "opts": ["better", "gooder", "more good"], "ans": 0},
    {"part": "Revision 3", "section": "I. Choose the best answer A, B, or C", "q": "Question 5: Ganh Da Dia has many natural __________.", "opts": ["rocks", "land", "deserts"], "ans": 0},
    {"part": "Revision 3", "section": "I. Choose the best answer A, B, or C", "q": "Question 6: Let's bring __________ biscuits and fruit for our picnic.", "opts": ["some", "a", "an"], "ans": 0},
    {"part": "Revision 3", "section": "I. Choose the best answer A, B, or C", "q": "Question 7: You __________ litter in the national park. Keep it clean!", "opts": ["must", "mustn't", "should"], "ans": 1},
    {"part": "Revision 3", "section": "I. Choose the best answer A, B, or C", "q": "Question 8: Lan is very __________. She likes talking to everyone and making new friends.", "opts": ["shy", "careful", "friendly"], "ans": 2},
    {"part": "Revision 3", "section": "I. Choose the best answer A, B, or C", "q": "Question 9: Ha Long Bay is famous for its thousands of rocks and __________.", "opts": ["islands", "waterfalls", "plasters"], "ans": 0},
    {"part": "Revision 3", "section": "I. Choose the best answer A, B, or C", "q": 'Question 10: Phong: "Let\'s go to Phong Nha Cave this weekend!" - Mai: "______________________________"', "opts": ["Yes, I do.", "That's a great idea!", "You're welcome."], "ans": 1},

    {
        "part": "Revision 3",
        "section": "II. Read about three students (A-C) and match them with the statements (1-5)",
        "passage": (
            "**A.** Nam is tall with short black hair. He is very kind and helpful. Right now, he is reading a comic book.\n\n"
            "**B.** Hoa has long hair and a round face. She is shy with strangers, but she is creative. She is drawing a birthday card for her friend now.\n\n"
            "**C.** Phong is chubby and wears glasses. He is talkative and funny. He loves telling jokes, but he often forgets his ruler."
        ),
        "q": "1. The student has long hair and a round face.",
        "opts": ["A (Nam)", "B (Hoa)", "C (Phong)"],
        "ans": 1,
    },
    {"part": "Revision 3", "section": "II. Read about three students (A-C) and match them with the statements (1-5)", "q": "2. The student likes telling jokes to make people laugh.", "opts": ["A (Nam)", "B (Hoa)", "C (Phong)"], "ans": 2},
    {"part": "Revision 3", "section": "II. Read about three students (A-C) and match them with the statements (1-5)", "q": "3. The student is creative and shy.", "opts": ["A (Nam)", "B (Hoa)", "C (Phong)"], "ans": 1},
    {"part": "Revision 3", "section": "II. Read about three students (A-C) and match them with the statements (1-5)", "q": "4. He is reading a book at the moment.", "opts": ["A (Nam)", "B (Hoa)", "C (Phong)"], "ans": 0},
    {"part": "Revision 3", "section": "II. Read about three students (A-C) and match them with the statements (1-5)", "q": "5. He often forgets his school things.", "opts": ["A (Nam)", "B (Hoa)", "C (Phong)"], "ans": 2},
]

WRITTEN = [
    # ======================== REVISION 1 - III. REARRANGE ========================
    {
        "part": "Revision 1",
        "section": "III. Rearrange the words to complete the sentence",
        "prompt": "1. street / My / noisier / your / than / street / is //",
        "answers": ["My street is noisier than your street."],
    },
    {
        "part": "Revision 1",
        "section": "III. Rearrange the words to complete the sentence",
        "prompt": "2. modern / is / City house / than / country house / more //",
        "answers": [
            "City house is more modern than country house.",
            "A city house is more modern than a country house.",
        ],
    },
    {
        "part": "Revision 1",
        "section": "III. Rearrange the words to complete the sentence",
        "prompt": "3. mustn't / You / make / in / noise / the / class //",
        "answers": ["You mustn't make noise in the class."],
    },

    # ======================== REVISION 2 - III. REARRANGE ========================
    {
        "part": "Revision 2",
        "section": "III. Rearrange the words to complete the sentence",
        "prompt": "1. many / famous / and pagodas / temples / has / Ha Noi //",
        "answers": [
            "Ha Noi has many famous temples and pagodas.",
            "Ha Noi has many famous pagodas and temples.",
        ],
    },
    {
        "part": "Revision 2",
        "section": "III. Rearrange the words to complete the sentence",
        "prompt": "2. apple / some / milk / an / and / on / There / table. / is / the //",
        "answers": [
            "There is an apple and some milk on the table.",
            "There is some milk and an apple on the table.",
        ],
    },
    {
        "part": "Revision 2",
        "section": "III. Rearrange the words to complete the sentence",
        "prompt": "3. How / water / every day / do / much / drink / you / ?",
        "answers": ["How much water do you drink every day?"],
    },

    # ======================== REVISION 3 - III. REARRANGE ========================
    {
        "part": "Revision 3",
        "section": "III. Rearrange the words to complete the sentence",
        "prompt": "1. always / in / watches / He / TV / the / evening //",
        "answers": ["He always watches TV in the evening."],
    },
    {
        "part": "Revision 3",
        "section": "III. Rearrange the words to complete the sentence",
        "prompt": "2. are / How / islands / there / many / in / Ha Long Bay / ?",
        "answers": ["How many islands are there in Ha Long Bay?"],
    },
    {
        "part": "Revision 3",
        "section": "III. Rearrange the words to complete the sentence",
        "prompt": "3. peaceful / My / is / neighbourhood / more / yours / than //",
        "answers": ["My neighbourhood is more peaceful than yours."],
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

st.title("📘 ENGLISH 6 – REVISION TEST")
st.write("Kiểm tra & ôn tập trực tuyến (Revision 1, 2, 3) • Chấm điểm tự động • Lưu từng lượt làm")

with st.sidebar:
    st.header("Thông tin học sinh")
    student_name = st.text_input("Họ và tên", placeholder="Nhập họ tên")
    class_name = st.text_input("Lớp", placeholder="Ví dụ: 6/1")
    st.divider()
    st.subheader("Chọn phần kiểm tra")
    part_options = ["Tất cả (Full đề)", "Revision 1", "Revision 2", "Revision 3"]
    selected_part = st.selectbox("Phạm vi làm bài:", part_options)
    st.divider()
    st.caption("Em có thể làm bài nhiều lần. Mỗi lần nộp sẽ được ghi thành một lượt riêng.")

filtered_mcq = [q for q in MCQ if selected_part == "Tất cả (Full đề)" or q["part"] == selected_part]
filtered_written = [q for q in WRITTEN if selected_part == "Tất cả (Full đề)" or q["part"] == selected_part]

st.info(f"Phạm vi đang chọn: **{selected_part}** — Gồm **{len(filtered_mcq)} câu trắc nghiệm** và **{len(filtered_written)} câu sắp xếp từ**. Hãy đọc kỹ câu hỏi trước khi nộp bài.")

with st.form("english6_full_test", clear_on_submit=False):
    st.header("PHẦN A – TRẮC NGHIỆM & ĐỌC HIỂU")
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
        labels = ["A", "B", "C"]
        choices = [f"{labels[j]}. {opt}" for j, opt in enumerate(item["opts"])]
        mcq_responses[str(i + 1)] = st.radio(
            f"Câu {i + 1}. {item['q']}",
            choices,
            index=None,
            key=f"mcq_{selected_part}_{i}",
            label_visibility="visible",
        )

    st.divider()
    st.header("PHẦN B – SẮP XẾP TỪ THÀNH CÂU")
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
            correct_label = ["A", "B", "C"][item["ans"]]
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
        review_flags = f"Bộ đề: Tiếng Anh 6 | Phạm vi: {selected_part}"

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
    c1.metric("Trắc nghiệm & Đọc hiểu", f"{record['mcq_correct']}/{record['mcq_total']}")
    c2.metric("Sắp xếp từ", f"{record['written_correct']}/{record['written_total']}")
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

    with st.expander("Xem đáp án trắc nghiệm & đọc hiểu"):
        for item in result["mcq_review"]:
            symbol = "✅" if item["is_correct"] else "❌"
            st.markdown(f"{symbol} **[{item['part']}] Câu {item['number']}.** {item['question']}")
            st.write(f"Em chọn: {item['selected']}  |  Đáp án mẫu: {item['correct']}")

    with st.expander("Xem đáp án phần sắp xếp từ"):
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

st.caption("Ứng dụng kiểm tra ôn tập Tiếng Anh 6 dựa trên tracnghiem6.docx. Giáo viên nên rà soát đáp án trước khi dùng chính thức.")
