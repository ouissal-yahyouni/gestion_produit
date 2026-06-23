import tkinter as tk
from user import User
class FormAdmin:
    def __init__(self,admin:User) -> None:
      self.admin=admin
      self.root= tk.Tk()
      self.root.geometry('600x400')
      self.root.title("Formulaire Gestion des Utilisateurs")
      self.frameAuth=tk.LabelFrame(self.root,text="Authentification",padx=20,pady=20)
      self.frameAuth.pack(expand=1)

      self.lblLogin=tk.Label(self.frameAuth,text='Login')
      self.lblLogin.grid(row=0,column=0,sticky=tk.NW)

      self.entryLogin=tk.Entry(self.frameAuth)
      self.entryLogin.grid(row=0,column=1)

      self.lblPwd=tk.Label(self.frameAuth,text='Password')
      self.lblPwd.grid(row=1,column=0,sticky=tk.NW)

      self.entryPwd=tk.Entry(self.frameAuth)
      self.entryPwd.grid(row=1,column=1)

      self.lblRole=tk.Label(self.frameAuth,text='Rôle')
      self.lblRole.grid(row=2,column=0,sticky=tk.NW)

      self.entryRole=tk.Entry(self.frameAuth)
      self.entryRole.grid(row=2,column=1)

      self.frameButton=tk.Frame(self.root)
      self.frameButton.pack()
      self.btnAjouter=tk.Button(self.frameButton,text='Ajouter',command=self.ajouter)
      self.btnAjouter.pack(side=tk.LEFT)
      self.btnEnregistrer=tk.Button(self.frameButton,text='Enregistrer',command=self.enregistrer)
      self.btnEnregistrer.pack(side=tk.LEFT)
      

      self.root.mainloop()

    def ajouter(self):
        self.admin.ajouter(User(self.entryLogin.get(),self.entryPwd.get(),self.entryRole.get()))

    def enregistrer(self):
        self.admin.enregistrer()