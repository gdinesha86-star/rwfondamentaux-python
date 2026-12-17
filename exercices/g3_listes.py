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

print("appli 3.6")
arrivage_lundi = ["Pommes", "Carottes"] 
arrivage_mardi = ["Miel de montagne", "Pommes"]
arrivages = arrivage_lundi+arrivage_mardi
print(" , ".join(arrivages))
print(f"Pomme est affiché {arrivages.count("Pommes")} fois car il est présent dans les deux listes initiales.")

print("appli 3.7")
magasin = ("Issoire", "63500", 2019)
ville, cp, annee =magasin
print (f"Ville : {ville} code postal {cp} annee {annee}")
# magasin[2]=2003
#TypeError: 'tuple' object does not support item assignment
scores_satisfaction = (4, 5, 3, 4, 5, 4, 2)
print(f"la note 4 apparait {scores_satisfaction.count(4)} fois")
print(f"le premier 5 apparait a la position {scores_satisfaction.index(5)}")
print(f"la moyenne est de {round((sum(scores_satisfaction) / len(scores_satisfaction)),2)}")

print("Activité de fin")
semaine_1 = (62.5, 48.0, 71.2, 55.9, 80.3, 59.6)
semaine_2 = (58.4, 52.1, 69.8, 61.0, 91.7, 64.2)
jours = ("lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi")
total1=sum(semaine_1)
total2=sum(semaine_2)
print(f"{(total2 - total1) / total1:.1%}")
print(f"Le meilleur jour de la semaine 2 est le {semaine_2.index(max(semaine_2))+1}eme jours qui est un {jours[semaine_2.index(max(semaine_2))]} et qui a pour valeur {max(semaine_2)}")
analyse=list(semaine_2)
analyse[jours.index("jeudi")]=66.0
analyse.append(35.5)
print(analyse)
analyse.pop(analyse.index(min(analyse)))
print(f"Moyenne de analyse : {sum(analyse)/len(analyse)}")
analyse.sort(reverse=True)
print(analyse[:3])
print('-'.join(jours))