from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.dialog  import MDDialog
from kivy.lang import Builder
import sqlite3
import bcrypt

class Hallog(MDScreen):
    pass

    def __init__(self, **kwargs):
        Builder.load_file("kv/hallog.kv")
        super().__init__(**kwargs)

    def loginAcc(self):
        email = self.ids.email.text.strip().lower()
        password = self.ids.password.text
        print("DEBUG loginAcc:", email)

        # cek input kosong
        if not (email and password):
            print("DEBUG: gagal - kosong")
            self.dialog = MDDialog(
                text="Password dan email tidak boleh kosong! Untuk mengulangi klik di luar box.",
                radius=[20, 7, 20, 7],
            )
            self.dialog.open()
            return
        
        conn = None
        try:
            # ambil data user berdasarkan email
            conn = sqlite3.connect('C:/Users/YOGA/OneDrive/Documents/SQLite/PersonaQuest.db')
            c = conn.cursor()
            c.execute("SELECT username, password FROM member WHERE email = ?", (email,))
            row = c.fetchone()
            print("DEBUG: row =", row)
        
            if row is None:
                print("DEBUG: gagal - email tidak ada")
                self.dialog = MDDialog(
                    text="Maaf email tidak terdaftar! untuk mengulangi klik di luar box.",
                    radius=[20, 7, 20, 7],
                )
                self.dialog.open()
                return
        
            nama_user, hashed_password = row
            print("DEBUG: nama_user =", nama_user)

            # cek password benar
            if not bcrypt.checkpw(password.encode('utf-8'), hashed_password):
                print("DEBUG: gagal - password salah")
                self.dialog = MDDialog(
                    text="Password salah! Untuk mengulangi klik di luar box.",
                    radius=[20, 7, 20, 7],
                )
                self.dialog.open()
                return

                # jika lolos semua
            print("DEBUG: LOGIN SUKSES, pindah ke beranda")
            app = MDApp.get_running_app()
            app.logged_user = nama_user
            self.manager.current = "beranda"

        except Exception as e:
            print("Error saat login:", e)
        finally:
            if conn:
                conn.close()
