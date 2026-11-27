from livre import Livre

livre = Livre("1984", "George Orwell", 1949, 9.90)
print(livre.to_json())

solde = livre.promo(5.0)
print("Original :", livre.prix, "| Promo :", solde.prix)

print(Livre.from_json(livre.to_json()) == livre)

catalogue = [livre, solde, Livre("Dune", "Frank Herbert", 1965, 12.5)]
for l in sorted(catalogue):
    print(f"{l.prix:6.2f}€  {l.titre}")

try:
    livre.prix = 1
except Exception as e:
    print("Immuable :", type(e).__name__)
