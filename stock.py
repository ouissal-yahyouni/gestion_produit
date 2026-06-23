from produit import Produit
import pickle
class Stock:
    def __init__(self,nom,adresse) -> None:
        self.setNom(nom)
        self.setAdresse(adresse)
        self.__produits=list()
   
    def getNom(self):
        return self.__nom
    def getAdresse(self):
        return self.__adresee

    def getProduits(self):
        return self.__produits

    def setNom(self,nom):
        if len(nom)>0:
            self.__nom=nom
        else:
            raise Exception("Attention le nom ne doit pas être vide !")
    
    def setAdresse(self,adresse):
        if len(adresse)>0:
            self.__adresee=adresse
        else:
            raise Exception("Attention l'adresse ne doit pas être vide !")

    def __str__(self) -> str:
        return self.__nom +" "+ self.__adresee

    def add(self,produit:Produit):
        if not self.exists(produit.getId()):
            self.__produits.append(produit)
        else:
            raise Exception(" Attention Il existe déjà un produit avec cet Id !") 

    

    def show(self):
        print (self)
        for produit in self.__produits:
            produit.afficherHorizontal()
    def save(self):
        fichier=open("produit.bin","wb")
        pickle.dump(self.__produits,fichier)
        fichier.close()
    def load(self):
        fichier=open("produit.bin","rb")
        self.__produits= pickle.load(fichier)
        fichier.close()
        Produit.auto=self.getMaxId()

    def exists(self,id)->bool:
        for produit in self.__produits:
            if produit.getId()==id:
                return True
        return False 
         
    def search(self,id)->Produit:
        for produit in self.__produits:
            if produit.getId()==id:
                return produit
               
    def remove(self,produit:Produit):
        self.__produits.remove(produit)

    def getMaxId(self):
        m=self.__produits[0].getId()
        for i in range(1,len(self.__produits)):
            if self.__produits[i].getId()>m:
                m=self.__produits[i].getId()
        return m        