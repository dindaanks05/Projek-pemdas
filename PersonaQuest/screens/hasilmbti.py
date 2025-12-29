# screens/hasilmbti.py
from kivy.uix.screenmanager import Screen
from kivy.properties import StringProperty, DictProperty, ListProperty
from kivy.utils import get_color_from_hex

# WARNA TEMA UNTUK MASING-MASING KELOMPOK MBTI
MBTI_COLORS = {
    "ENTJ": "#89619c", "ENTP": "#89619c", "INTJ": "#89619c", "INTP": "#89619c",
    "ENFJ": "#6ba56d", "ENFP": "#6ba56d", "INFJ": "#6ba56d", "INFP": "#6ba56d",
    "ESTJ": "#7fbbbd", "ESFJ": "#7fbbbd", "ISTJ": "#7fbbbd", "ISFJ": "#7fbbbd",
    "ESTP": "#dbbd22", "ESFP": "#dbbd22", "ISTP": "#dbbd22", "ISFP": "#dbbd22",
}


class HasilMBTIScreen(Screen):
    # teks panjang diisi dari Excel melalui deskripsi_dict
    text_kelebihan = StringProperty("")
    text_kekurangan = StringProperty("")
    text_hubungan = StringProperty("")
    text_karier = StringProperty("")
    image_src = StringProperty("")
    mbti_type = StringProperty("")
    nickname = StringProperty("")

    # menyimpan dict lengkap deskripsi (deskripsi, karakter, sahabat, dll.)
    data = DictProperty({})

    # warna tema
    theme_color = StringProperty("#89619c")
    title_bg_rgba = ListProperty([0.54, 0.38, 0.61, 1])

    def on_pre_enter(self, *args):
        self.update_theme()

    def update_theme(self):
        """
        Update warna tema berdasarkan tipe MBTI.
        """
        hex_color = self.data.get(
            "color",
            MBTI_COLORS.get(self.mbti_type, "#89619c")
        )
        self.theme_color = hex_color
        self.title_bg_rgba = get_color_from_hex(hex_color)

    def set_result(self, mbti_code, nickname, deskripsi_dict):
        """
        Dipanggil dari QuizMBTI setelah hasil dihitung.

        mbti_code: string, misal "INFJ"
        nickname:  string, misal "Advokat"
        deskripsi_dict: dict dari Excel, contoh key:
            {
                "deskripsi": "...",
                "karakter": "...",
                "kelebihan": "...",
                "kelemahan": "...",
                "hubungan": "...",
                "sahabat": "...",
                "karier": "...",
                "color": "#6ba56d"
            }
        """
        import os
        import glob
        foto_dir = "PersonaQuest/kv/asset/foto"
        all_files = glob.glob(os.path.join(foto_dir, "*.jpg")) + glob.glob(os.path.join(foto_dir, "*.JPG"))
        print("=== SEMUA FILE DI FOLDER FOTO ===")
        for f in all_files:
            print(f"- {os.path.basename(f)}")

        path = f"PersonaQuest/kv/asset/foto/{mbti_code}.jpg"
        abs_path = os.path.abspath(path)
        print(f"\nMBTI CODE: {mbti_code}")
        print(f"PATH: {path}")
        print(f"ABS PATH: {abs_path}")
        # print("MBTI IMAGE PATH:", abs_path)
        print("FIX EXISTS:", os.path.exists(path))

        variations = [
            f"PersonaQuest/kv/asset/foto/{mbti_code}.jpg",
            f"PersonaQuest/kv/asset/foto/{mbti_code.lower()}.jpg",
            f"PersonaQuest/kv/asset/foto/{mbti_code.upper()}.JPG"
        ]
        
        for var in variations:
            print(f"CEK {var}: {os.path.exists(var)}")

        self.image_src = path # if os.path.exists(path) else "kv/asset/foto/default.jpg" 
        self.mbti_type = mbti_code
        self.nickname = nickname
        self.data = deskripsi_dict or {}

        # set text property (kalau mau di-bind di KV)
        self.text_kelebihan = self.data.get("deskripsi", "")
        self.text_kekurangan = self.data.get("karakter", "")
        self.text_kelebihan = self.data.get("kelebihan", "")
        self.text_kekurangan = self.data.get("kelemahan", "")
        self.text_hubungan = self.data.get("hubungan", "")
        self.text_hubungan = self.data.get("sahabat", "")
        self.text_karier = self.data.get("karier", "")

        # update warna tema
        self.update_theme()

        # ISI LANGSUNG LABEL PAKAI IDS (AMAN DENGAN .get)
        ids = self.ids

        label = ids.get("deskripsi_label")
        if label:
            label.text = self.data.get("deskripsi", "")

        label = ids.get("karakter_label")
        if label:
            label.text = self.data.get("karakter", "")

        label = ids.get("kelebihan_label")
        if label:
            label.text = self.data.get("kelebihan", "")

        label = ids.get("kelemahan_label")
        if label:
            label.text = self.data.get("kelemahan", "")

        label = ids.get("hubungan_label")
        if label:
            label.text = self.data.get("hubungan", "")

        label = ids.get("sahabat_label")
        if label:
            label.text = self.data.get("sahabat", "")

        label = ids.get("karier_label")
        if label:
            label.text = self.data.get("karier", "")
