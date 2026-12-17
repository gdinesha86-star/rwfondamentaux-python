#Indexation: Un caractère à la fois

ville = "Issoire"
print(ville[0])
print(ville[3])
print(ville[-1])
print(ville[-2])
print(ville, end="")


Nom  = "Simplon"
print(Nom[0])
print(Nom[1])
print(Nom[2])
print(Nom[3])
print(Nom[4])
print(Nom[5])
print(Nom[6])

Nom  = "Simplon"
print(Nom, end=" ")
print(Nom, end="")
Nom  = "Fromage de chèvre"
print(Nom[0])
print(Nom[1])
print(Nom[2])
print(Nom[3])
print(Nom[4])
print(Nom[5])
print(Nom[6])
print(Nom[7])
print(Nom[8])
print(Nom[9])
print(Nom[10])
print(Nom[11])
print(Nom[12])
print(Nom[13])
print(Nom[14])
print(Nom[15])
print(Nom[16])
print(Nom, end="")

date_vente = "2026-02-04"
annee = date_vente[0:4]
mois = date_vente[5:7]
jour = date_vente[8:10]
print(annee, mois, jour)
print(annee)
print(date_vente[:4])
print(date_vente[5:])

print(date_vente.replace("-","  +--+  "))

produit = "Miel de montagne"
print(len(produit))
print("montagne" in produit)
print("Montagne" in produit)
print("bio" not in produit)
print(produit.lower())

magasin_brut = "  riom paris lyon "
magasin = magasin_brut.strip().capitalize()
print(f"{magasin_brut} devient {magasin}")

prix_brut = "5,80"
prix = float(prix_brut.replace(",", "."))
print(prix * 2)

print(magasin_brut.title())

Date = "Checked:    01/02/2026     "
Date_format = Date.replace("/","-").strip()
print(Date_format)
print(f"{Date} devient {Date_format}")

#Testing and reworking