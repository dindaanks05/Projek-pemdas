from kivy.uix.screenmanager import Screen
from kivymd.uix.label import MDLabel
from kivy.lang import Builder

Builder.load_file("kv/hasileq.kv")

class Hasileq(Screen):
    def show_result(self, answers):
        total_score = sum(a for a in answers if a is not None)
        max_score = len(answers) * 5

        if total_score >= max_score * 0.75:
            level = "Tinggi"
            narrative = (
                "1. Anda memiliki kecerdasan emosional yang sangat baik.\n"
                "2. Anda mampu mengenali, mengelola, dan mengekspresikan emosi "
                "dengan positif serta membangun hubungan yang sehat.\n"
                "Anda cenderung tetap tenang dalam menghadapi tekanan, mampu mengendalikan emosi secara positif, dan dapat menjalin hubungan sosial yang sehat serta harmonis."
            )
        elif total_score >= max_score * 0.5:
            level = "Sedang"
            narrative = (
                "1. Kecerdasan emosional Anda berada pada tingkat yang cukup baik.\n"
                "2. Masih terdapat beberapa aspek yang dapat ditingkatkan, "
                "terutama dalam pengelolaan emosi dan empati.\n"
                "Anda memiliki dasar kecerdasan emosional yang baik, dan dengan latihan yang berkelanjutan seperti meningkatkan kesadaran diri, mengendalikan emosi, serta memperkuat empati dan keterampilan komunikasi—kemampuan ini dapat berkembang ke tingkat yang lebih tinggi."
            )
        else:
            level = "Rendah"
            narrative = (
                "1. Kecerdasan emosional Anda masih perlu ditingkatkan.\n"
                "2. Disarankan untuk lebih melatih kesadaran diri, "
                "pengendalian emosi, dan kemampuan berinteraksi sosial.\n"
                "Anda mungkin mudah merasa cemas, marah, atau tertekan ketika menghadapi masalah, dan terkadang mengalami hambatan dalam menjalin hubungan sosial atau bekerja sama dengan orang lain."
            )

        self.ids.score_label.text = f"Skor Anda: {total_score} / {max_score}"
        self.ids.level_label.text = f"Tingkat Kecerdasan Emosional: {level}"
        self.ids.narrative_label.text = narrative