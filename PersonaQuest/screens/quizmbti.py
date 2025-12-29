import os
import pandas as pd
from collections import Counter

from kivy.properties import ListProperty, DictProperty, NumericProperty
from kivy.factory import Factory
from kivy.app import App
from kivymd.uix.screen import MDScreen
from kivymd.toast import toast
from kivy.utils import get_color_from_hex 

# ====== KONFIG: PATH FILE EXCEL ======
BASE_DIR = os.path.dirname(os.path.dirname(__file__))

QUESTION_EXCEL = os.path.join(
    BASE_DIR, "kv", "asset", "excel", "Daftar Pertanyaan Tes MBTI.xlsx"
)
DESKRIPSI_EXCEL = os.path.join(
    BASE_DIR, "kv", "asset", "excel", "Deskripsi MBTI.xlsx"
)

MBTI_COLORS = {
    "ENTJ": "#89619c", "ENTP": "#89619c", "INTJ": "#89619c", "INTP": "#89619c",
    "ENFJ": "#6ba56d", "ENFP": "#6ba56d", "INFJ": "#6ba56d", "INFP": "#6ba56d",
    "ESTJ": "#7fbbbd", "ESFJ": "#7fbbbd", "ISTJ": "#7fbbbd", "ISFJ": "#7fbbbd",
    "ESTP": "#dbbd22", "ESFP": "#dbbd22", "ISTP": "#dbbd22", "ISFP": "#dbbd22",
}

_DESK_DF = None
def load_deskripsi_mbti():
    global _DESK_DF
    if _DESK_DF is None:
        df = pd.read_excel(DESKRIPSI_EXCEL)
        df = df.set_index("Kategori")
        _DESK_DF = df
    return _DESK_DF

def get_mbti_detail(mbti_code):
    df = load_deskripsi_mbti()
    row = df.loc[mbti_code]

    data = {
        "deskripsi": str(row["Deskripsi"]),
        "karakter": str(row["Karakter"]),
        "kelebihan": str(row["Kelebihan"]),
        "kelemahan": str(row["Kelemahan"]),
        "hubungan": str(row["Hubungan"]),
        "sahabat":  str(row["Sahabat"]),
        "karier":   str(row["Karier"]),
    }
    print("DEBUG DETAIL DESKRIPSI 80:", mbti_code, data["deskripsi"][:80])
    color_hex = MBTI_COLORS.get(mbti_code, "#89619c")
    data["color"] = color_hex
    data["color_rgba"] = get_color_from_hex(color_hex)
    return data


# mapping julukan sesuai kolom di excel (sesuaikan kalau beda)
MBTI_NICKNAME = {
    "INTJ": "Sang Arsitek",
    "INTP": "Ahli Logika",
    "ENTJ": "Sang Komandan",
    "ENTP": "Pendebat",
    "INFJ": "Advokat",
    "INFP": "Mediator",
    "ENFJ": "Protagonis",
    "ENFP": "Juru Kampanye",
    "ISTJ": "Logistikus",
    "ISFJ": "Pembela",
    "ESTJ": "Sang Pengawas",
    "ESFJ": "Konsul",
    "ISTP": "Virtuoso",
    "ISFP": "Petualang",
    "ESTP": "Pengusaha",
    "ESFP": "Penghibur",
}
class QuizScreen(MDScreen):
    questions = ListProperty()
    answers = DictProperty({})
    page_size = 10
    current_page = 0
    max_page = NumericProperty(0) # mulai dari halaman 0

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        print("DEBUG: init QuizScreen")
        print("DEBUG: jumlah soal (awal) =", len(self.questions))

    def on_kv_post(self, base_widget):
        print("DEBUG: on_kv_post QuizScreen")
        self.load_questions()
        print("DEBUG: jumlah soal (setelah load) =", len(self.questions))
        self.build_all_questions()

    def load_questions(self):
        # LANGSUNG PAKAI PATH ABSOLUT DI SINI (raw string)
        #excel_path = "C:\Users\YOGA\OneDrive\Documents\Pojek Semester 1\PersonaQuest\kv\asset\excel\Daftar Pertanyaan Tes MBTI.xlsx"
        print("DEBUG load_questions, excel_path:", QUESTION_EXCEL)

        df = pd.read_excel(QUESTION_EXCEL)
        df = df.dropna(subset=["No", "Pertanyaan", "Golongan"])

        self.questions = []
        for _, row in df.iterrows():
            no = row["No"]
            if pd.isna(no):
                continue
            self.questions.append(
                {
                    "no": int(no),
                    "text": str(row["Pertanyaan"]),
                    "type": str(row["Golongan"]).strip(),   # 1 huruf: E/I/S/N/T/F/J/P
                    "reverse": int(row.get("Reverse", 0)),  # 0 atau 1
                }
            )
        self.max_page = (len(self.questions) - 1) // self.page_size
        print("DEBUG: selesai load_questions, total =", len(self.questions))

    def build_all_questions(self):
        print("DEBUG: build_all_questions dipanggil")
        #print("DEBUG ids:", self.ids.keys())
        container = self.ids.get("questions_container")
        if container is None:
            print("DEBUG: questions_container TIDAK ADA")
            return

        container.clear_widgets()

        # hitung batas soal untuk halaman ini
        start = self.current_page * self.page_size
        end = start + self.page_size
        page_questions = self.questions[start:end]  # HANYA 10 SOAL

        for q in page_questions:
            qb = Factory.QuestionBox()
            qb.no = q["no"]
            qb.question_text = q["text"]
            # kalau sebelumnya sudah ada jawaban, set selected_value
            existing = self.answers.get(q["no"])
            if existing:
                qb.selected_value = existing
            container.add_widget(qb)
            print("DEBUG: tambah soal", q["no"])

        container.height = container.minimum_height
        print("DEBUG: total widget di container =", len(container.children))

    #fungsi untuk cek semua soal di halaman sudah terjawab:
    def current_page_all_answered(self):
        start = self.current_page * self.page_size
        end = start + self.page_size
        page_questions = self.questions[start:end]
        for q in page_questions:
            if q["no"] not in self.answers:
                return False
        return True
    
    #fungsi next/prev:
    def go_next_page(self):
        if not self.current_page_all_answered():
            toast("Isi semua jawaban di halaman ini dulu.")
            return
        
        max_page = (len(self.questions) - 1) // self.page_size
        print("DEBUG max_page:", max_page)
        if self.current_page < max_page:
            self.current_page += 1
            print("DEBUG current_page:", self.current_page)
            self.build_all_questions()
        else :
            self.calculate_score()

    def go_previous_page(self):
        if self.current_page > 0:
            self.current_page -= 1
            self.build_all_questions()

    def set_answer(self, no_soal, value):
        if no_soal:
            self.answers[no_soal] = value
            # update tampilan QuestionBox yang sesuai
            #for child in self.ids.questions_container.children:
            #    if getattr(child, "no", None) == no_soal:
            #        child.selected_value = value
            #        break

    def calculate_score(self):
        score = Counter({"E": 0, "I": 0, "S": 0, "N": 0, "T": 0, "F": 0, "J": 0, "P": 0})
        for q in self.questions:
            no = q["no"]
            if no not in self.answers:
                continue
            jawaban = self.answers[no]
            letter = q["type"]
            reverse = q.get("reverse", 0)
            val = 6 - jawaban if reverse else jawaban - 1
            score[letter] += val

        ei = "E" if score["E"] >= score["I"] else "I"
        sn = "S" if score["S"] >= score["N"] else "N"
        tf = "T" if score["T"] >= score["F"] else "F"
        jp = "J" if score["J"] >= score["P"] else "P"
        mbti_type = ei + sn + tf + jp
        toast(f"Tipe MBTI kamu: {mbti_type}")

        self.show_result_screen(mbti_type)

    def show_result_screen(self, mbti_type):
        app = App.get_running_app()
        sm = app.wm

        detail = get_mbti_detail(mbti_type)
        nickname = MBTI_NICKNAME.get(mbti_type, "")

        hasil_screen = self.manager.get_screen("hasil_mbti")
        hasil_screen.set_result(mbti_type, nickname, detail) # deskripsi_dict)
        self.manager.current = "hasil_mbti"