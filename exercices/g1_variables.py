# Guide 1 - Variables, types et operateurs
Shop = "Lyon"
Quantity = 700
Price_per_unit = 2.5
print(Shop)
print(Quantity)
print(Price_per_unit)

stock = 40
stock = stock - 6
print(stock)

quantity = 7
price = 3.4
shop = "Dijon"
In_stock = True
print(type(quantity))
print(type(price))
print(type(shop))
print(type(In_stock))

ville = "Annecy"
nb_clients = 30
panier_moyen = 17.28
objectif_atteint = False
code_postal = "42100"

print(type(ville))
print(type(nb_clients))
print(type(panier_moyen))
print(type(objectif_atteint))
print(type(code_postal))

quantity = 12
price_unit = 3.2
montant = quantity * price_unit
print(montant)
print(round(montant, 2))

price_ht = 10
print(price_ht + price_ht * 5.5 / 100)
print((price_ht + price_ht) * 5.5 / 100)

print("le panier " + "des volcans")
print("*|*" * 20)

#Sales of Goat_cheese 
Price = 5.80
Quantity = 4
Total = Quantity * Price
Price_ht = 12
print(Price_ht + Price_ht * 5.5 / 100)

Un_Carton = 6
Bouteille = 50
Carton_total = Bouteille // Un_Carton
Remaining = Bouteille % Un_Carton
print(Carton_total)
print(Remaining)

Magasin_1 = 377.50
Magasin_2 = 279.10
Magasin_3 = 276.50
Total = Magasin_1 + Magasin_2 + Magasin_3
print(Total)
Average = Total // 3
print(Average)

ca_semaine = 377.50
objectif = 350
print(ca_semaine >= objectif)
print("Riom" == "riom")

montant = 64
ville = "Riom"
livraison_gratuite = montant >= 60 or ville == "Clermont"
print(livraison_gratuite)

Quantity = 8
Price_per_unit = 5.80
Category = "Crèmerie"
Amount = Quantity * Price_per_unit
print(Amount)
Big_scale = (Amount > 40) and (Category == "Crèmerie")
print(Big_scale) 
Quantity_anormale = (Quantity <= 0) or (Quantity > 100)
print(Quantity_anormale)

###Dix questions, dix lignes de code
# Question 1. Is 8 an even number?
print(8 % 2 == 0)

# Question 2. Remainder of 45 by 7 ?
print(45 % 7)

# 3. 3 to the power of 5 ?
print(3 ** 5)

# 4. Is sum of 12, 15 and 7 greater than 30 ?
print(12 + 15 + 7 > 30)

# 5. Is 25 divided by 5 greater than or equal to 6 ?
print(25 / 5 >= 6)

# 6. Is 4 multiplied by 5 equal to 20 ?
print(4 * 5 == 20)

# 7. Is sum of 6 and 9 less than difference between 20 and 10 ?
print(6 + 9 < 20 - 10)

# 8. Is 10 greater than 5 and is 2 less than 3 ?
print(10 > 5 and 2 < 3)

# 9. Is 2 times 3 greater than 5, or is 20 divided by 4 less than 6 ?
print(2 * 3 > 5 or 20 / 4 < 6)

# 10. Is the square of 4 different from double 8 ?
print(4 ** 2 != 8 * 2)

produit = "Pommes"
quantite = 6
montant = 6 * 3.20
print(f"{quantite} kg de {produit} vendus pour {montant} euros")
print(f"{quantite} kg de {produit} vendus pour {montant:.2f} euros")

ca = 377.50
objectif = 350
print(f"Écart à l'objectif : {ca - objectif:.2f} €")

Magasin = "Issoire"
ca = 276.50
nb_ventes= 16
Moyen = ca / nb_ventes
print(f"Magasin : {Magasin}")
print(f"Chiffre d'affaires : {ca:.2f} €")
print(f"Montant moyen par vente : {Moyen:.2f} €")


#*-*-*-*-*-*--Testing*-*-*-*--*-*-*-*-*--*-*-*--*-*


print("Bonjour!")
print("Guten Morgan!")
print("Hallo!")

# nom, quantité, prix
Produits = [
("Water", 3, 1.5),
("Ice cream", 2, 2.5),
("Jus", 4, 1.85),
("Pomme",5, 1.99),
("Donut", 3, 3.6),
("Chips", 5, 1.46),
("Formage", 7, 6.5),
("Tea", 1, 2.50),
("Chocolate", 3, 1.80),
("Yogurt", 5, 0.70),
]

Total = 0
for n, q, p in Produits:
    amount = q*p
    print(n, ":", q, "x", p, "=", amount)
    Total = Total + amount
    print ("--------------")   
print ("Total:", Total)

print("    " * 5)
print("Merci")
print("_" * 20)

#Testing and learning
