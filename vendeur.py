from user import User
from form_principal import FormPrincipal
from stock import Stock
class Vendeur(User):
    def __init__(self, login: str, pwd: str, role: str ) -> None:
        super().__init__(login, pwd, role)
        self.stock=Stock("Magasin Central","Hay Amal")
    def afficherInterface(self):
        FormPrincipal(self)
        