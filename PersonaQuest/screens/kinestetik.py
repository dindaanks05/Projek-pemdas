from kivymd.app import App
from kivymd.uix.screen import MDScreen
from kivy.lang import Builder

class Kinestetik(MDScreen):
    def __init__(self, **kwargs):
        Builder.load_file("kv/kinestetik.kv")
        super().__init__(**kwargs)