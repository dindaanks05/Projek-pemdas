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

        self.wm = WindowManager(transition=NoTransition())

        screens = [
            Hallog(name = "hallog"),
            Daftar(name = "daftar"),
            Beranda(name = "beranda"),
            QuizScreen(name = "quizmbti"),
            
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

    
if __name__ == '__main__':
    LabelBase.register(name = "TT-Slabs", fn_regular = "kv/asset/font/OttineSlab-Regular.ttf")
    LabelBase.register(name = "OpenSans", fn_regular = "kv/asset/font/OpenSans-Bold.ttf")
    LabelBase.register(name = "Monradok", fn_regular = "kv/asset/font/MonradokTrial-Regular.otf")
    LabelBase.register(name = "LeagueSpartan", fn_regular = "kv/asset/font/leaguespartan-bold.ttf")
    PersonaQuest().run()
    