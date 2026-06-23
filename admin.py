from user import User
from form_admin import FormAdmin
import pickle
class Admin(User):
    def __init__(self, login: str, pwd: str, role: str) -> None:
        super().__init__(login, pwd, role)
    def afficherInterface(self):
        FormAdmin(self)
       
    def ajouter(self,u:User):
        self.users.append(u)
    def enregistrer(self):
        fichier=open("users.bin","wb")
        pickle.dump(self.users,fichier)
        fichier.close()