class Produit:
    auto=0
    def __init__(self,designation:str,prix:float):
        Produit.auto+=1
        self.setId(Produit.auto)
        self.setDesignation(designation)
        self.setPrix(prix)
        
    def getId(self):
        return self.__id
    def getDesignation(self):
        return self.__designation

    def getPrix(self):
        return self.__prix

    def setId(self,id):
        if id>0:
            self.__id=id
        else: 
             raise Exception("Attention l'Id doit etre strictement positif !")
    def setDesignation(self,designation):
        if len(designation)>0:
            self.__designation=designation
        else:
             raise Exception("Attention la designation ne doit pas etre vide !")

    def setPrix(self,prix):
        if prix>0:
            self.__prix =prix
        else:
            raise Exception("Attention Le prix doit etre strictement positif !")
    
    def __str__(self):
        return str(self.__id ) +'\t'+ self.__designation +'\t'+str(self.__prix)

    def afficherHorizontal(self)   :
        print(self)
        
    def afficherVertical(self)   :
        print('Id=',self.__id)
        print('Désignation=',self.__designation)
        print('Prix=',self.__prix)