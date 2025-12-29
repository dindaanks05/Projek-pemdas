from kivymd.app import MDApp
from kivy.lang import Builder
from kivymd.uix.screenmanager import ScreenManager
from kivy.core.text import LabelBase
from kivy.core.window import Window
from kivy.uix.screenmanager import NoTransition

Window.maximize()

from screens.screen import *
from screens.beranda import Beranda
from screens.quizmbti import QuizScreen
from screens.profil import ProfilFormScreen, ProfilDetailScreen
from screens.panduan_mbti import PanduanMBTIScreen
from screens.defmbti import DefMBTIScreen
from screens.hasilmbti import HasilMBTIScreen
from screens.screen import *


class WindowManager(ScreenManager):
    pass

class PersonaQuest(MDApp):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.logged_user = None
        self.profil_data ={
            "nama": "",
            "jk": "",
            "umur": "",
            "pekerjaan": "",
        }

    def build(self):
        Builder.load_file("kv/hallog.kv")
        Builder.load_file("kv/daftar.kv")
        Builder.load_file("kv/beranda.kv")
        Builder.load_file("kv/quizmbti.kv")
        Builder.load_file("kv/profil.kv")
        Builder.load_file("kv/panduan_mbti.kv")
        Builder.load_file("kv/defmbti.kv")
        Builder.load_file("kv/hasilmbti.kv")
        Builder.load_file("kv/kecerdasan.kv")
        Builder.load_file("kv/emosional.kv")
        Builder.load_file("kv/panduaneq.kv")
        Builder.load_file("kv/teseq.kv")
        Builder.load_file("kv/hasileq.kv")
        Builder.load_file("kv/about_us.kv")

        self.wm = WindowManager(transition=NoTransition())

        screens = [
            Hallog(name = "hallog"),
            Daftar(name = "daftar"),
            Beranda(name = "beranda"),
            QuizScreen(name = "quizmbti"),
            Gayabel(name="gayabel"),
            Visual(name="visual"),
            Auditori(name="auditori"),
            Kinestetik(name="kinestetik"),
            Panduangb(name="panduangb"), 
            Tesgb(name="tesgb"),
            Hasilgb(name="hasilgb"),
            DefMBTIScreen(name="defmbti"),
            PanduanMBTIScreen(name="panduan_mbti"),
            HasilMBTIScreen(name="hasil_mbti"),
            Kecerdasan(name = "kecerdasan"),
            Emosional(name = "emosional"),
            Panduaneq(name = "panduaneq"),
            Teseq(name = "teseq"),
            Hasileq(name = "hasileq"),
            AboutUs(name = "about_us")
            
        ]

        for screen in screens:
            self.wm.add_widget(screen)
            
        return self.wm
    
    def on_start(self):
        # matikan animasi di content_manager di dalam screen Beranda
        #beranda_screen = self.wm.get_screen("beranda")
        #beranda_screen.ids.content_manager.transition = NoTransition()
        pass
    
    def logout(self):
        self.wm.current = "hallog"

    def submit_profil(self, nama, jk, umur, pekerjaan):
        # simpan data ke atribut app
        self.profil_data["nama"] = nama
        self.profil_data["jk"] = jk
        self.profil_data["umur"] = umur
        self.profil_data["pekerjaan"] = pekerjaan

        # pindah ke detail profil lewat content_manager di Beranda
        beranda_screen = self.wm.get_screen("beranda")
        beranda_screen.ids.content_manager.current = "profil_detail"

    def reset_tes(self):
        tes_page = self.wm.get_screen("tesgb")
        tes_page.current_question = 0
        tes_page.score = {"V": 0, "A": 0, "K": 0}
        tes_page.load_question()

    # ==== FUNGSI UNTUK SKALA MBTI DI PANDUAN ====
    def set_scale_choice(self, index):
        """Dipanggil dari PanduanMBTIScreen saat user menekan titik skala."""
        screen = self.wm.get_screen("panduan_mbti")
        ids = [
            screen.ids.btn_sangat_tidak,
            screen.ids.btn_tidak,
            screen.ids.btn_netral,
            screen.ids.btn_setuju,
            screen.ids.btn_sangat_setuju,
        ]
        # reset semua titik ke putih
        for btn in ids:
            btn.md_bg_color = (1, 1, 1, 1)
            btn.text_color = (0, 0, 0, 1)

        # titik yang dipilih jadi biru
        selected = ids[index]
        selected.md_bg_color = (0.31, 0.38, 0.65, 1)  # biru
        selected.text_color = (1, 1, 1, 1)


    
if __name__ == '__main__':
    import os
    foto_dir = "PersonaQuest/kv/asset/foto"
    if os.path.exists(foto_dir):
        files = os.listdir(foto_dir)
        print("FILE DI FOLDER FOTO:", [f for f in files if f.endswith('.jpg')])
    else:
        print("FOLDER FOTO TIDAK DITEMUKAN!")

    BASE_DIR = os.path.dirname(__file__)
    LabelBase.register(name = "TT-Slabs", fn_regular = "kv/asset/font/OttineSlab-Regular.ttf")
    LabelBase.register(name = "OpenSans", fn_regular = "kv/asset/font/OpenSans-Bold.ttf")
    LabelBase.register(name = "Monradok", fn_regular = "kv/asset/font/MonradokTrial-Regular.otf")
    LabelBase.register(name = "LeagueSpartan", fn_regular = "kv/asset/font/leaguespartan-bold.ttf")
    LabelBase.register(name = "TTSlabs", fn_regular = "kv/asset/font/TTSlabsTrial-Bold.otf")
    LabelBase.register(name = "Glacial", fn_regular = "kv/asset/font/Glacial-Indifference.otf")
    PersonaQuest().run()
    