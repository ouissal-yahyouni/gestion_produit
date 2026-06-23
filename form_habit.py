import tkinter as tk
from tkinter import tix
from stock import Stock
from habit import Habit
from tkinter import messagebox as msg
class FormHabit:
    def __init__(self,vendeur) -> None:
        self.vendeur=vendeur
        self.stock=self.vendeur.stock#Stock("Magasin Central","Hay Amal")
        try:
            self.stock.load()
        except Exception as ex:
            msg.showwarning("File error",ex)
        self.currentHabit:Habit=None

        self.root=tk.Tk()
        self.root.geometry("900x500")
        self.root.title("Formulaire  : Gestion des Habits")
        self.root.iconbitmap("pdt.ico")        
        self.frameInfoHabit=tk.LabelFrame(self.root,text="Info Habit",font=["Arial","16","bold","italic"],padx=10,pady=10,relief="groove",bd=10)
        self.frameInfoHabit.pack(expand=tk.YES)
        self.lblDesign=tk.Label(self.frameInfoHabit,text="Désignation",foreground="blue",font="Arial 16 bold")
        self.lblDesign.grid(row=0,column=0,sticky=tk.W)
        self.entryDesign=tk.Entry(self.frameInfoHabit,foreground="brown",font="Arial 16 bold")
        self.entryDesign.grid(row=0,column=1)
        self.lblPrix=tk.Label(self.frameInfoHabit,text="Prix",foreground="blue",font="Arial 16 bold")
        self.lblPrix.grid(row=1,column=0,sticky=tk.W)        
        self.entryPrix=tk.Entry(self.frameInfoHabit,foreground="brown",font="Arial 16 bold")
        self.entryPrix.grid(row=1,column=1)
        self.lblColor=tk.Label(self.frameInfoHabit,text="Couleur",foreground="blue",font="Arial 16 bold")
        self.lblColor.grid(row=2,column=0,sticky=tk.W)        
        self.entryColor=tk.Entry(self.frameInfoHabit,foreground="brown",
        font="Arial 16 bold")
        self.entryColor.grid(row=2,column=1)
        self.lblTaille=tk.Label(self.frameInfoHabit,text="Taille",
        foreground="blue",font="Arial 16 bold")
        self.lblTaille.grid(row=3,column=0,sticky=tk.W)        
        self.entryTaille=tk.Entry(self.frameInfoHabit,foreground="brown",
        font="Arial 16 bold")
        self.entryTaille.grid(row=3,column=1)
        self.frameButton= tk.LabelFrame(self.root,text="Action",
        font="Arial 14 bold italic",padx=10,pady=10,relief="groove",bd=10)
        self.frameButton.pack()
        self.btnAdd=tk.Button(self.frameButton,text="Ajouter",
        font="Arial 16 bold",bd=10,bg="blue",fg="white",command=self.add)
        self.btnAdd.pack(side=tk.LEFT)
        self.btnShow=tk.Button(self.frameButton,text="Afficher",
        font="Arial 16 bold",bd=10,bg="blue",fg="white",command=self.show)
        self.btnShow.pack(side=tk.LEFT)
        self.btnLoad=tk.Button(self.frameButton,text="Charger",
        font="Arial 16 bold",bd=10,bg="blue",fg="white",command=self.load)
        self.btnLoad.pack(side=tk.LEFT)
        self.btnSave=tk.Button(self.frameButton,text="Enregistrer",
        font="Arial 16 bold",bd=10,bg="blue",fg="white",command=self.save)
        self.btnSave.pack(side=tk.LEFT)

        self.btnUpdate=tk.Button(self.frameButton,text="Modifier",
        font="Arial 16 bold",bd=10,bg="blue",fg="white",command=self.update)
        self.btnUpdate.pack(side=tk.LEFT)

        self.btnDelete=tk.Button(self.frameButton,text="Supprimer",
        font="Arial 16 bold",bd=10,bg="blue",fg="white",command=self.delete)
        self.btnDelete.pack(side=tk.LEFT)

        self.btnSearch=tk.Button(self.frameButton,text="Chercher",
        font="Arial 16 bold",bd=10,bg="blue",fg="white",command=self.search)
        self.btnSearch.pack(side=tk.LEFT)

        self.frameSearch=tk.LabelFrame(self.root,text="Recherche",
        font="Arial 16 bold",bd=10,padx=10,pady=10)
        self.lblIdSearch=tk.Label(self.frameSearch,text="Id",font="Arial 12 bold")
        self.lblIdSearch.grid(row=0,column=0)
        
        self.entryIdSearch=tk.Entry(self.frameSearch,font="Arial 12 bold")
        self.entryIdSearch.grid(row=0,column=1)

        self.btnOkSearch=tk.Button(self.frameSearch,text="Ok",
        font="Arial 12 bold",command=self.okSearch)
        self.btnOkSearch.grid(row=1,column=0)
        self.btnAnnulerSearch=tk.Button(self.frameSearch,text="Annuler",
        font="Arial 12 bold",  command=self.cancelSearch)
        self.btnAnnulerSearch.grid(row=1,column=1)



        

        self.btnFermer=tk.Button(self.root,text="Fermer",
        font="Arial 16 bold",bd=10,bg="red",fg="white",command=self.root.destroy)
        self.btnFermer.pack(side=tk.BOTTOM)
        self.root.mainloop()   

    def add(self):
        try:
            self.stock.add(Habit(self.entryDesign.get(),float(self.entryPrix.get()),self.entryColor.get(),self.entryTaille.get()))
        except Exception as ex:
            msg.showwarning("Attention",ex)

    def show(self):
        fenetre=tix.Tk()
        fenetre.geometry("680x200")
        fenetre.title("Liste des Habits")
        fenetre.iconbitmap("pdt.ico") 
        sw=tix.ScrolledWindow(fenetre)
        sw.pack(expand=1,fill=tk.BOTH)
        i=0
        habit:Habit=None
        for item in self.stock.getProduits():
            if isinstance(item,Habit):
                habit=item
                entryId=tk.Entry(sw.window,font="Arial 12 bold", fg="blue",width=4)
                entryId.insert(0,habit.getId())
                entryId.grid(row=i,column=0)

                entryDesign=tk.Entry(sw.window,font="Arial 12 bold", fg="blue")
                entryDesign.insert(0,habit.getDesignation())
                entryDesign.grid(row=i,column=1)

                entryPrix=tk.Entry(sw.window,font="Arial 12 bold", fg="blue",width=6)
                entryPrix.insert(0,habit.getPrix())
                entryPrix.grid(row=i,column=2)

                entryColor=tk.Entry(sw.window,font="Arial 12 bold", fg="blue")
                entryColor.insert(0,habit.getCouleur())
                entryColor.grid(row=i,column=3)

                entryTaille=tk.Entry(sw.window,font="Arial 12 bold", fg="blue")
                entryTaille.insert(0,habit.getTaille())
                entryTaille.grid(row=i,column=4)
                i+=1

        fenetre.mainloop()
    def load(self):
        self.stock.load()
    def save(self):
        self.stock.save()
    def update(self):
        pass
    def delete(self):
        if not self.currentHabit is None:
            self.stock.remove(self.currentHabit)
            self.clearEntry()
            self.currentHabit=None
        else:
            msg.showwarning("Attention","Commencez par une recherche avant de supprimer !")
    def search(self):
        self.frameSearch.pack()
    def okSearch(self):
        self.clearEntry()
        try:

            if self.stock.exists(int(self.entryIdSearch.get())):
                self.currentHabit=self.stock.search(int(self.entryIdSearch.get()))
                self.entryDesign.insert(0,self.currentHabit.getDesignation())
                self.entryPrix.insert(0,self.currentHabit.getPrix())
                self.entryColor.insert(0,self.currentHabit.getCouleur())
                self.entryTaille.insert(0,self.currentHabit.getTaille())

            else:
                msg.showinfo("Message","Habit innexistant")
        except Exception as ex:
            msg.showwarning("Error",ex)



        self.frameSearch.pack_forget()
    def cancelSearch(self):
        self.frameSearch.pack_forget()

    def clearEntry(self):
        self.entryDesign.delete(0,tk.END)
        self.entryPrix.delete(0,tk.END)
        self.entryColor.delete(0,tk.END)
        self.entryTaille.delete(0,tk.END)
