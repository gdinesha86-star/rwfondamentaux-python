# Guide 3 - Listes et tuples : ranger des séries de valeurs

magasins = ["Clermont", "Riom", "Issoire"]
ca_journalier = [62.5, 48.0, 71.2, 55.9, 80.3, 59.6]
vide = []
print(magasins)
print(ca_journalier)
print(type(magasins))
print(len(vide))

ca_journalier = [62.5, 48.0, 71.2, 55.9, 80.3, 59.6]
print(ca_journalier[0])
print(ca_journalier[-1])
print(ca_journalier[1:4])
print(ca_journalier[:3])
print(ca_journalier[-2:])


Jours = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi"]
ca_journalier = [10.1, 15.2, 20.3, 34.4, 45.5, 59.6]
print(Jours[5],ca_journalier[5])

panier = ["Pommes", "Carottes", "Miel de montagne"]
panier.append("Jus de pomme")
panier.insert(1, "Yaourt nature")
panier[0] = "Pommes bio"
panier.remove("Carottes")
dernier = panier.pop()
print(panier)
print(f"Retiré : {dernier}")


# Application 3.4"

montants = [19.2, 4.2, 59.4, 33.6, 23.2, 7.5]
montantsTriee=sorted(montants);
print(f"Liste avant tri {montants}\nListe après tri{montantsTriee}")
montants.sort(reverse=True)
print(f"3 premiers de la liste {montants[:3]}")

# Application 3.5
quantites = [4, 2, 5, 2, 6, 2, 8, 1,60]
nbVente=len(quantites)
quantitesTotal=sum(quantites)
moyenne=round((quantitesTotal/nbVente),2)
maxi=max(quantites)
mini=min(quantites)
print(f"Nombre de ventes : {nbVente} quantité total {quantitesTotal} quantite moyenne {moyenne} quantite max et min {maxi} {mini}")
print(f"Nombre de 2 {quantites.count(2)}")

# Calcul médiane
quantiteTrie=sorted(quantites)
longueurQte = len(quantiteTrie)
if longueurQte%2 != 0:
    mediane =quantiteTrie[longueurQte//2]
else :
    milieu = quantiteTrie[(longueurQte//2)]
    milieu2 = quantiteTrie[(longueurQte//2)-1]
    mediane = (milieu2+milieu)/2
print(f"La médiane de la liste {quantiteTrie} est {mediane}")

# ******