# Dictionnaires et ensembles : structurer et dédoublonner

stock = {"Pommes": 40, "Carottes": 25, "Miel de montagne": 12}
print(stock)
print(len(stock))
print(type(stock))

stock = {"Pommes": 40, "Carottes": 25, "Miel de montagne": 12}
print(stock["Pommes"])
print(stock.get("Carottes"))
print(stock.get("Kiwi"))
print(stock.get("Kiwi", 0))
print("Kiwi" in stock)

stock = {"Pommes": 40, "Carottes": 25}
stock["Miel de montagne"] = 12
stock["Pommes"] = 34
stock["Carottes"] = stock["Carottes"] + 10
del stock["Miel de montagne"]
retire = stock.pop("Carottes")
print(stock)
print(retire)


ca_magasins = {"Clermont": 377.50, "Riom": 279.10, "Issoire": 276.50}
print(list(ca_magasins.keys()))
print(list(ca_magasins.values()))
print(list(ca_magasins.items()))
print(f"CA total : {sum(ca_magasins.values()):.2f} €")
print(f"Meilleur CA : {max(ca_magasins.values())} €")
print(f"Meilleur magasin : {max(ca_magasins, key=ca_magasins.get)}")

ventes = [
    {"id": "V001", "magasin": "Clermont", "produit": "Carottes", "quantite": 1, "prix": 2.10},
    {"id": "V005", "magasin": "Riom", "produit": "Yaourt nature", "quantite": 5, "prix": 1.50},
    {"id": "V009", "magasin": "Issoire", "produit": "Fromage de chèvre", "quantite": 4, "prix": 5.80},
]
print(len(ventes))
premiere = ventes[0]
print(premiere["produit"])
print(ventes[2]["magasin"])
montant = ventes[1]["quantite"] * ventes[1]["prix"]
print(f"{montant:.2f}")


produits_vendus = ["Pommes", "Miel", "Pommes", "Carottes", "Miel", "Pommes"]
produits_uniques = set(produits_vendus)
print(len(produits_vendus))
print(len(produits_uniques))
print(sorted(produits_uniques))
print("Miel" in produits_uniques)

clients = ["C12", "C07", "C12", "C33", "C07", "C12", "C41", "C33", "C05"]

clermont = {"Pommes", "Carottes", "Miel de montagne", "Jus de pomme"}
issoire = {"Pommes", "Carottes", "Fromage de chèvre"}
print(sorted(clermont | issoire))
print(sorted(clermont & issoire))
print(sorted(clermont - issoire))
print(sorted(clermont ^ issoire))

clients_janvier = {"C05", "C07", "C12", "C33", "C41"}
clients_fevrier = {"C07", "C12", "C50", "C61"}

stock_riom = {"Pommes": 30, "Yaourt nature": 48, "Jus de pomme": 24, "Eau gazeuse": 60}
prix = {"Pommes": 3.20, "Yaourt nature": 1.50, "Jus de pomme": 3.50, "Eau gazeuse": 0.90, "Miel de montagne": 9.90}
produits_vendus_riom = ["Yaourt nature", "Jus de pomme", "Pommes", "Eau gazeuse", "Yaourt nature",
                        "Pommes", "Jus de pomme", "Yaourt nature", "Eau gazeuse", "Pommes"]