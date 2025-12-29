from kivymd.app import App
from kivymd.uix.screen import MDScreen
from kivy.lang import Builder

class Visual(MDScreen):
    def __init__(self, **kwargs):
        Builder.load_file("kv/visual.kv")
        super().__init__(**kwargs)