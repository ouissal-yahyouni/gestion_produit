import pickle
from tkinter import messagebox as msg
class User:
    def __init__(self,login:str,pwd:str,role:str='') -> None:
        self.setLogin(login)
        self.setPwd(pwd)
        self.setRole(role)

    def setLogin(self,login):
        self.__login=login
    def getLogin(self):
        return self.__login

    def setPwd(self,pwd):
        self.__pwd=pwd
    def getPwd(self):
        return self.__pwd

    def setRole(self,role):
        self.__role=role
    def getRole(self):
        return self.__role

    def __str__(self) -> str:
        return self.__login+'\t'+self.__pwd+'\t'+self.__role

    def afficherInterface(self):
        pass
    def authentifier(self):
        self.chargerUsers()
        item:User
        u:User=None
        for item in self.users:
            if item.getLogin()==self.__login and item.getPwd()==self.__pwd:
                if item.getRole()=='admin':
                    from admin import Admin
                    u=Admin(item.getLogin(),item.getPwd(),item.getRole())
                    
                elif item.getRole()=='vendeur':
                    from vendeur import Vendeur
                    u=Vendeur(item.getLogin(),item.getPwd(),item.getRole())
                    
                    
        if  u is None: 
            msg.showwarning("Erreur d'Authentification","Login ou Password Erroné !")

        else:
            u.users=self.users
            u.afficherInterface()

    def chargerUsers(self):
        try:
            fichier=open("users.bin","rb")
            self.users=pickle.load(fichier)
            fichier.close()
        except Exception as ex:
            msg.showwarning("File Error",ex)
            fichier=open("users.bin","wb")
            self.users=list()
            from admin import Admin
            self.users.append(Admin('admin','admin','admin'))
            pickle.dump(self.users,fichier)
            fichier.close()



