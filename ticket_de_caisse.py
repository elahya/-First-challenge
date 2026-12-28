artticle = str(input("saisis le nom de l'article: "))
prix = float(input("saisis le prix de l'article: "))
quantite = int(input("saisis la quantité: "))
remise = float(input("remise en %: "))
total = prix * quantite
montant_remise = total * quantite /100
a_payer = total - montant_remise 
print(f"{total}*{quantite}")
print(f"total : {total:.2f} DH")
print(f"remise :{montant_remise:.2f} DH")
print(f"A_payer : {a_payer:.2f} DH")