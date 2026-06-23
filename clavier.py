from produit import Produit
from habit import Habit
class Clavier:
    @staticmethod
    def getString(msg)->str:
        return input(msg)

    @staticmethod
    def getConfirmation(msg)->str:
        error= True
        while error:
            rep=input(msg)
            if rep=="o" or rep=="O" or rep=="N" or rep=="n":
                error=False
        return rep

    @staticmethod
    def getInt(msg)->int:
        error=True
        while error:
            try:
                rep=int(Clavier.getString(msg))
                error=False
            except Exception as ex:
                print(ex)
        return rep
    @staticmethod
    def  getFloat(msg)->float:
        error=True
        while error:
            try:
                rep=float(Clavier.getString(msg))
                error=False
            except Exception as ex:
                print(ex)
        return rep

    @staticmethod
    def getProduit()->Produit:
        error=True
        while error:
            #id=Clavier.getInt("Tapez l'id du produit ? ")
            design= Clavier.getString("Tapez la désignation du produit ? ")
            prix= Clavier.getFloat("Tapez leprix du produit ? ")
            try:
                p=Produit(design,prix)
                error=False
            except Exception as ex:
                print(ex)
                
        return p

    @staticmethod
    def getHabit()->Habit:
        error=True
        while error:
            #id=Clavier.getInt("Tapez l'id du produit ? ")
            design= Clavier.getString("Tapez la désignation du produit ? ")
            prix= Clavier.getFloat("Tapez leprix du produit ? ")
            couleur= Clavier.getString("Tapez la couleur du produit ? ")
            taille= Clavier.getString("Tapez la taille du produit ? ")

            try:
                p=Habit(design,prix,couleur,taille)
                error=False
            except Exception as ex:
                print(ex)
                
        return p