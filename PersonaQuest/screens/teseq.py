from kivymd.app import MDApp
from kivy.uix.boxlayout import BoxLayout
from kivymd.uix.label import MDLabel
from kivy.uix.button import Button
from kivy.lang import Builder
from kivy.uix.togglebutton import ToggleButton
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.properties import NumericProperty, ListProperty
import pandas as pd
import os

Builder.load_file("kv/teseq.kv")

SCORES = {
    "sangat setuju": 5,
    "setuju": 4,
    "netral": 3,
    "tidak setuju": 2,
    "sangat tidak setuju": 1
}

df = pd.read_excel("PersonaQuest/kv/asset/excel/TesKecerdasanEmosional.xlsx")  
QUESTIONS = df["question"].tolist()
print(df.columns)
print(os.getcwd())

OPTIONS = [
    "sangat setuju",
    "setuju",
    "netral",
    "tidak setuju",
    "sangat tidak setuju"
]

class Teseq(Screen):
    current_index = NumericProperty(0)
    answers = ListProperty([])


    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.answers = [None] * len(QUESTIONS)
        
    def build_page(self):
        container = self.ids.question_container
        container.clear_widgets()

        start = self.current_index
        end = min(start + 4, len(QUESTIONS))

        for i in range(start, end):
            q_label = MDLabel(
                text=f"{i+1}. {QUESTIONS[i]}", 
                theme_text_color="Custom",
                text_color=("#393941ff"),
                font_name= "Glacial",
                font_size= "18sp",
                size_hint_y=None, 
                height=40,
                halign="center"
            )
            container.add_widget(q_label)
            option_layout = BoxLayout(size_hint_y=None, height=40)

            for opt in OPTIONS:
                btn = ToggleButton(
                    text=opt,
                    group=f"q{i}",
                    font_name="Glacial",
                    font_size= "14sp"
                )
                btn.bind(
                    on_press=lambda btn, qi=i, o=opt: self.save_answer(qi, o)
                )
                option_layout.add_widget(btn)

            container.add_widget(option_layout)

    def on_kv_post(self, base_widget):
        self.build_page()

    def save_answer(self, question_index, option):
        self.answers[question_index] = SCORES[option] 

    def next_page(self, instance):
        if self.current_index + 4 < len(QUESTIONS):
            self.current_index += 4
            self.build_page()
        else:
            result_screen = self.manager.get_screen("hasileq")
            result_screen.show_result(self.answers)
            self.manager.current = "hasileq"
