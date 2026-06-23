import tkinter as tk
from form_habit import FormHabit
class FormPrincipal:
    def __init__(self,vendeur) -> None:
        self.vendeur=vendeur
        self.root=tk.Tk()
        self.root.geometry("800x500")
        self.root.title("Formulaire principal : Gestion des produits")
        self.root.iconbitmap("pdt.ico")
        self.lblBienvenu=tk.Label(self.root,text="Bienvenu dans l'application Gestion des Produits",
        font="Arial 16 bold",pady=10)
        self.lblBienvenu.pack()
        self.frameButton=tk.Frame(self.root,background="yellow",padx=15,pady=15)
        self.frameButton.pack(expand=1)

        self.btnGestHabit=tk.Button(self.frameButton,text="Gestion des Habit",
        font="Arial 16 bold",bg="Blue",fg="white",bd=10,width=25,command=self.openFormHabit)
        self.btnGestHabit.pack(side="left")

        self.btnGestProduitElect=tk.Button(self.frameButton,text="Gestion des Produits Electriques",
        font="Arial 16 bold",bg="Blue",fg="white",bd=10,width=25)
        self.btnGestProduitElect.pack(side="left")

        self.btnQuitter=tk.Button(self.root,text="Quitter",
        font="Arial 16 bold",bg="red",fg="white",bd=10,command=self.root.destroy)
        self.btnQuitter.pack(side=tk.BOTTOM)
        self.root.mainloop()
    
    def openFormHabit(self):
        FormHabit(self.vendeur)