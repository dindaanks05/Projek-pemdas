from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivy.lang import Builder

class Panduaneq(MDScreen):
    def __init__(self, **kwargs):
        Builder.load_file("kv/panduaneq.kv")
        super().__init__(**kwargs)