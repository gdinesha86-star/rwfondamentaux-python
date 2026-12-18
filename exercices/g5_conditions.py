# Les conditions : faire décider votre programme

montant = 59.40
if montant >= 50:
    montant = montant * 0.9
    print("Remise de 10 % appliquée")
print(f"À payer : {montant:.2f} €")

ca = 279.10
objectif = 300
if ca >= objectif:
    print("Objectif atteint")
else:
    ecart = objectif - ca
    print(f"Objectif non atteint, il manque {ecart:.2f} €")