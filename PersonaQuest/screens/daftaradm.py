from kivymd.uix.screen import MDScreen
from kivy.lang import Builder
from kivymd.uix.dialog import MDDialog
import sqlite3
import bcrypt

class Daftar(MDScreen):
    pass

    def __init__(self, **kwargs):
        Builder.load_file("kv/daftaradm.kv")
        super().__init__(**kwargs)

    def submit(self):
        username = self.ids.username.text
        emailadm = self.ids.emailadm.text
        passadm = self.ids.passadm.text
        passconf = self.ids.passconf.txt

        #koneksi ke database
        conn = sqlite3.connect('/home/zahir/PersonaQuest.db')
        c = conn.cursor()
        c.execute("SELECT * FROM ADMINISTRATOR")
        db = c.ferchall()
        z = []
        for useradm in db:
            a = (useradm[1])
            z.append(a)
        if not len (passadm)<=7:
            conn = sqlite3.connect('/home/zahir/PersonaQuest.db')
            if not username == None:
                if  len(username)<3:
                    print()
                    self.dialog  = MDDialog(
                        text = "Ussername  minimal 3 karakter! Untuk mengulangi klik di luar box.",
                        radius = [20, 7, 20, 7]
                        )
                    self.dialog.open()
                elif  username in z:
                    print()
                    self.dialog = MDDialog(
                        text = "Username sudah terdaftar, untuk mengulangi klik di  luar box.",
                        radius = [20, 7, 20, 7]
                        )
                    self.dialog.open()
                else:
                    if passadm == passconf:
                       passadm = passadm.encode('utf-8')
                       passadm = bcrypt.hashpw(passadm, bcrypt.gensalt())

                       conn = sqlite3.connect('/home/zahir/PersonaQuest.db')
                       c = conn.cursor()

                       c.execute("INSERT INTO administrator(username, passadmin, emailadmin)VALUES(:username, :passadmin, :emailadmin)",
                       {
                           'username':  username,
                           'passadmin': passadm,
                           'emaiadmin': emailadm
                       })
                       conn.commit()
                       conn.close()
                       print()
                       self
       
        conn.commit()
        conn.close()