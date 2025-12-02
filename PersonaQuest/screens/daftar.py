from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.dialog import MDDialog
from kivy.lang import Builder
import sqlite3
import bcrypt

class Daftar(MDScreen):
    pass

    def __init__(self, **kwargs):
        Builder.load_file("kv/daftar.kv")
        super().__init__(**kwargs)

    def submit(self):
        username = self.ids.username.text
        email = self.ids.email.text
        nohp = self.ids.nohp.text
        password = self.ids.password.text
        passconf = self.ids.passconf.text
        
        if not len(username and email and password and passconf and nohp) < 1:
            #koneksi ke database
            conn = sqlite3.connect('C:/Users/YOGA/OneDrive/Documents/SQLite/PersonaQuest.db')
            c = conn.cursor()
            c.execute("""
            CREATE TABLE IF NOT EXISTS member(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                email TEXT NOT NULL,
                nohp TEXT NOT NULL,
                password BLOB NOT NULL
            )
            """)
            conn.commit()
            #select database
            c.execute("SELECT * FROM member")
            db = c.fetchall()
            z = []
            #mencari data di database lalu simpan di variabel z
            for user in db:
                a = (user[1])
                z.append(a)
            
            
            #parameter password min 8 karakter
            if len(password)<=8:
                conn = sqlite3.connect('C:/Users/YOGA/OneDrive/Documents/SQLite/PersonaQuest.db')
                if not username == None:
                    #parameter username min 3 karakter
                    if len (username)<3:
                        print()
                        self.dialog = MDDialog(
                            text = "Username minimal 3 karakter, untuk mengulangi klik di luar box",
                            radius =  [20, 7, 20, 7]
                            )
                        self.dialog.open()
                    #jika username ada di dalam database
                    elif username in z:
                        print()
                        self.dialog = MDDialog(
                            text="Username sudah terdaftar, untuk mengulangi klik diluar box",
                            radius=[20, 7, 20, 7]
                            )
                        self.dialog.open()
                    #parameter password dan konfirmasi password
                    else:
                        if password == passconf:
                            password = password.encode('utf-8')
                            #enskripsi password
                            password = bcrypt.hashpw(password, bcrypt.gensalt())

                            conn = sqlite3.connect('C:/Users/YOGA/OneDrive/Documents/SQLite/PersonaQuest.db')
                            c = conn.cursor()
                            c.execute("INSERT INTO member(username, email, nohp, password)" 
                            "VALUES(:username, :email, :nohp, :password)",
                            {
                                'username': username,
                                'email': email, 
                                'nohp': nohp,
                                'password': password
                            })
                            conn.commit()
                            conn.close()
                            print()
                            #jika berhasil insert atau daftar
                            self.dialog = MDDialog(
                                title = "S E L A M A T",
                                text = "Kamu telah terdaftar, silahkan login di halaman utama.",
                                radius = [20, 7, 20, 7]
                                )
                            self.dialog.open()

                        else:
                        #notif jika password berbeda dengan konfirmasi password
                            print()
                            self.dialog = MDDialog(
                                text = "Password harus sama dengan konfirmasi password, untuk mengulangi klik di luar box.",
                                radius = [20, 7, 20, 7]
                                )
                            self.dialog.open()
            else:
            #notif jika password kurang dari 8 karakter 
                print()
                self.dialog = MDDialog(
                    text="Password terlalu pendek minimal 8 karakter, untuk mengulangi klik di luar box",
                    radius=[20, 7, 20, 7],
                    )
                self.dialog.open()
        else:
            self.dialog = MDDialog(
                text = "Data diri tidak boleh kosong! Untuk mengulangi klik di luar box.",
                radius = [20, 7, 20, 7]
            )
            self.dialog.open()

        return
    