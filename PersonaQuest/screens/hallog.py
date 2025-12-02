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
        email = self.ids.email.text
        password = self.ids.password.text

        if not len(email or password) < 1:
            conn = sqlite3.connect('C:/Users/YOGA/OneDrive/Documents/SQLite/PersonaQuest.db')
            c = conn.cursor()
            c.execute("SELECT username, email, password FROM member")
            rows = c.fetchall()
            conn.close()

            userdata = {email: (username, hashed_pw) for (username, email, hashed_pw) in rows}

            #l = []  
            #n = []  

            #for user in db:
            #    a = user[1]  
            #    z = user[2]  
            #    l.append(a)
            #    n.append(z)
            #    userdata = dict(zip(l, n))

            if email in userdata:
                nama_user, hashed_password = userdata[email]
                if bcrypt.checkpw(password.encode(), hashed_password):
                    print("Berhasil login!")

                    app = MDApp.get_running_app()
                    app.logged_user = nama_user   
                    self.manager.current = "beranda"
                else:
                    self.dialog = MDDialog(
                        text = "Password salah! Untuk mengulangi klik di luar box.",
                        radius = [20, 7, 20, 7]
                    )
                    self.dialog.open()
                    return
            else:
                self.dialog = MDDialog(
                    text = "Maaf email tidak terdaftar! untuk mengulangi klik di luar box.",
                    radius = [20, 7, 20, 7]
                )
                self.dialog.open()
                return
        else:
            self.dialog = MDDialog(
                text = "Password dan email tidak boleh kosong! Untuk mengulangi klik di luar box.",
                radius = [20, 7, 20, 7]
            )
            self.dialog.open()
        return 
    
