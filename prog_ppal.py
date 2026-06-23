from produit import Produit
from clavier import Clavier
from stock import Stock
from os import system

choix=0
stock=Stock("Magasin Central","ISTA Khemisset")
stock.load()
Produit.auto=stock.getMaxId()
while choix!=7:
    system('cls')
    choix=Clavier.getInt("1. Ajouter\n2. Afficher\n3. Enregistrer\n4. Ouvrir\n"+
    "5. Supprimer\n6. Modifier\n7. Quitter\nTapez votre choix ? ")
    if choix==1:
        # produits.append(Clavier.getProduit())
        # add(produits,Clavier.getProduit())
        try:
            stock.add(Clavier.getHabit())
        except Exception as ex:
            print(ex)
            system('pause')
    elif choix==2:
        stock.show()
        system('pause')
    elif choix==3:
        stock.save()
    elif choix==4:
        stock.load()
        stock.show()
        system('pause')
    elif choix==5:
        id=Clavier.getInt("Tapez l'id du produit à supprimer ? ")
        if stock.exists(id):
            p=stock.search(id)
            p.afficherVertical()
            rep=Clavier.getConfirmation("Etes vous sûr de vouloir supprimer ce produit O/N ? ")
            if rep=="O" or rep =="o":
                stock.remove(p)

        else:
            print("Aucun produit ne possède cet id ? ")
            system('pause')
        
    elif choix==6:
        id=Clavier.getInt("Tapez l'id du produit à chercher ? ")
        if stock.exists(id):
            p=stock.search(id)
            p.afficherVertical()
            system('pause')
            choix=0
            while choix!=3:
                system('cls')
                choix=Clavier.getInt("1. Modifier Désignation\n2. "+
                "Modifier Prix\n3. Retour\nTapez votre choix ? ")
                if choix==1:
                    try:
                        p.setDesignation(Clavier.getString("Tapez la nouvelle désignation ? "))
                    except Exception as ex:
                        print(ex)
                        system('pause')
                elif choix==2:
                    try:
                        p.setPrix(Clavier.getFloat("Tapez le nouveau prix ? "))
                    except Exception as ex:
                        print(ex)
                        system('pause')


        else:
            print("Aucun produit ne possède cet id ? ")
            system('pause')

