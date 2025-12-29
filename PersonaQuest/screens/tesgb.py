from kivymd.uix.screen import MDScreen
from kivymd.app import MDApp
from kivy.lang import Builder
from kivy.properties import NumericProperty, DictProperty
import pandas as pd
import matplotlib.pyplot as plt
import os

Builder.load_file("PersonaQuest/kv/tesgb.kv")

df = pd.read_excel("PersonaQuest/kv/asset/excel/TesGayaBelajar.xlsx")
print("Kolom Excel:", df.columns)

questions = []
for i, row in df.iterrows():
    questions.append({
        "q": row["Pertanyaan"],
        "options": {
            "A": (row["A"], row["A_Kode"]),
            "B": (row["B"], row["B_Kode"]),
            "C": (row["C"], row["C_Kode"]),
        }
    })

judul_mapping = {
    "V": "VISUAL",
    "A": "AUDITORI",
    "K": "KINESTETIK"
}

deskripsi_gaya = {
    "V": """
Wah, tipe gaya belajarmu Visual! Yuk, kita lihat ciri-ciri gaya belajarmu:
1. Kamu lebih mudah mengerti informasi jika ada gambar atau visualnya.
2. Kamu senang membaca dan melihat diagram.
3. Kamu cenderung rajin dan teliti saat belajar.
4. Kamu suka hal-hal yang terlihat rapi dan menarik.
5. Kamu merasa kesulitan duduk diam dalam waktu lama.
6. Kamu juga memiliki minat dalam bermain game dan berolahraga.

Sebagai pembelajar visual, kamu sangat terbantu dengan tampilan yang teratur dan menarik. Cobalah membuat mind map, menonton video pembelajaran, atau memberi warna pada catatanmu. Semakin menarik visualnya, semakin cepat kamu memahami materi. Manfaatkan kekuatan penglihatanmu untuk belajar lebih efektif, ya!
""",

    "A": """
Wah, tipe gaya belajarmu Auditori! Yuk, kita lihat ciri-ciri gaya belajarmu:
1. Kamu lebih mudah menangkap informasi lewat pendengaran.
2. Kamu suka mendengarkan penjelasan secara langsung.
3. Kamu mudah mengulangi suara, intonasi, atau penjelasan yang kamu dengar.
4. Kamu suka berbicara dengan intonasi yang jelas.
5. Kamu lebih mudah paham info yang didengar dibanding yang dilihat.
6. Kamu senang berdiskusi dan menjelaskan sesuatu ke orang lain.

Sebagai pembelajar auditori, kamu akan lebih cepat memahami materi jika kamu mendengarnya berulang. Cobalah menggunakan rekaman suara, berdiskusi dengan teman, atau menjelaskan kembali materi dengan suaramu sendiri. Semakin sering kamu mendengar dan berbicara tentang materi, semakin mudah kamu mengingatnya. Manfaatkan kekuatan pendengaranmu untuk belajar lebih efektif, ya!
""",

    "K": """
Wah, tipe gaya belajarmu Kinestetik! Yuk, kita lihat ciri-ciri gaya belajarmu:
1. Kamu lebih nyaman bergerak saat belajar.
2. Kamu lebih cepat paham jika belajar sambil praktik langsung.
3. Belajar lebih asyik kalau kamu bisa menyentuh atau bergerak.
4. Kamu lebih mudah mengingat saat tubuhmu ikut aktif.
5. Kamu suka aktivitas fisik seperti olahraga atau eksperimen.
6. Kamu belajar paling efektif melalui aktivitas langsung.

Sebagai pembelajar kinestetik, kamu belajar paling efektif ketika tubuhmu ikut terlibat. Jangan ragu untuk membuat aktivitas belajar yang seru, seperti eksperimen, simulasi, atau permainan gerak. Semakin kamu aktif bergerak, semakin mudah kamu memahami dan mengingat materi. Yuk, manfaatkan energimu untuk menjadikan proses belajar lebih menyenangkan dan penuh pengalaman nyata!
"""
}

gambar_gaya = {
    "V": "kv/asset/foto/visual2.png",
    "A": "kv/asset/foto/auditori2.png",
    "K": "kv/asset/foto/kinestetik2.png"
}

class Tesgb(MDScreen):
    current_question = NumericProperty(0)
    score = DictProperty({"V": 0, "A": 0, "K": 0})
    total_questions = len(questions)


    def on_enter(self):
        self.load_question()

    def load_question(self):
        q = questions[self.current_question]
        self.ids.question_text.text = q["q"]
        self.ids.optA.text = "A. " + q["options"]["A"][0]
        self.ids.optB.text = "B. " + q["options"]["B"][0]
        self.ids.optC.text = "C. " + q["options"]["C"][0]
        self.update_progress()

    def choose_answer(self, answer):
        q = questions[self.current_question]
        selected_style = q["options"][answer][1]
        self.score[selected_style] += 1

        self.current_question += 1

        if self.current_question < len(questions):
            self.load_question()
        else:
            self.show_result()

    def update_progress(self):
        current = self.current_question + 1
        total = self.total_questions

        self.ids.progress_number.text = f"{current} / {total}"
        progress_percent = (current / total) * 100
        self.ids.progress_bar.value = progress_percent

    def buat_grafik(self):
        grafik_dir = os.path.join(os.path.dirname(__file__), "kv", "asset")
        os.makedirs(grafik_dir, exist_ok=True)
        labels = ["Visual (V)", "Auditorial (A)", "Kinestetik (K)"]
        values = [self.score["V"], self.score["A"], self.score["K"]]

        plt.figure(figsize=(5, 3))
        colors = ["#40704aff", "#86533fff", "#66446dff"]
        plt.barh(labels, values, color=colors)
        plt.xticks([])
        plt.yticks(labels)
        plt.box(False)
        plt.grid(False)

        grafik_path = os.path.join(grafik_dir, "grafik_gaya.png")
        plt.savefig(grafik_path, dpi=200, transparent=True, bbox_inches = 'tight')
        plt.close()

        return grafik_path

    def show_result(self):
        sorted_scores = sorted(self.score.items(), key=lambda x: x[1], reverse=True)
        top1 = sorted_scores[0]
        hasil_style = top1[0]
        
        app = MDApp.get_running_app()
        hasil_page = app.wm.get_screen("hasilgb")

        hasil_page.ids.hasil_judul.text = judul_mapping[hasil_style]
        hasil_page.ids.hasil_keterangan.text = deskripsi_gaya[hasil_style]
        hasil_page.ids.hasil_gambar.source = gambar_gaya[hasil_style]

        grafik_path = self.buat_grafik()
        hasil_page.ids.grafik_gaya.source = grafik_path

        app.root.current = "hasilgb"
