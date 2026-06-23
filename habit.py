from produit import Produit
class Habit(Produit):
    def __init__(self, designation: str, prix: float,couleur:str,taille:str):
        super().__init__( designation, prix)
        self.setCouleur(couleur=couleur)
        self.setTaille(taille)
   
    def getCouleur(self):
        return self.__couleur
    def getTaille(self):
        return self.__taille

    def setCouleur(self,couleur):
        if len(couleur)>0:
            self.__couleur=couleur
        else:
            raise Exception("Attention la couleur ne doit pas être vide ! ")
    def setTaille(self,taille):
        if len(taille)>0:
            self.__taille=taille
        else:
            raise Exception("Attention la taille ne doit pas être vide ! ")
    def __str__(self):
        return super().__str__()+'\t'+self.__couleur+'\t'+self.__taille
    def afficherVertical(self):
         super().afficherVertical()
         print('Couleur=',self.__couleur)
         print('Taille=',self.__taille)