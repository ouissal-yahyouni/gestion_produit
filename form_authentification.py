import tkinter as tk
from user import User
class FormAuthentification:
    def __init__(self) -> None:
      self.root= tk.Tk()
      self.root.geometry('600x400')
      self.root.title("Formulaire d'Authentification")
      self.frameAuth=tk.LabelFrame(self.root,text="Authentification",padx=20,pady=20)
      self.frameAuth.pack(expand=1)

      self.lblLogin=tk.Label(self.frameAuth,text='Login')
      self.lblLogin.grid(row=0,column=0,sticky=tk.NW)

      self.entryLogin=tk.Entry(self.frameAuth)
      self.entryLogin.grid(row=0,column=1)

      self.lblPwd=tk.Label(self.frameAuth,text='Password')
      self.lblPwd.grid(row=1,column=0,sticky=tk.NW)

      self.entryPwd=tk.Entry(self.frameAuth,show='*')
      self.entryPwd.grid(row=1,column=1)

      self.btnOk=tk.Button(self.frameAuth,text='Ok',command=self.ok)
      self.btnOk.grid(row=2,column=0,columnspan=2,sticky=tk.NSEW)
      self.root.mainloop()

    def ok(self):
        user=User(self.entryLogin.get(),self.entryPwd.get())
        user.authentifier()