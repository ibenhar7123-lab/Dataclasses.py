from film import Film, favoris_to_json, favoris_from_json

films = [Film("Pulp Fiction", "Quentin Tarantino", 1994, 8.9),
         Film("Dune", "Denis Villeneuve", 2021, 8.0)]
for f in sorted(films):
    print(f.titre, f.note, "classique" if f.est_classique() else "récent")

js = favoris_to_json(films)
print(js)
print(favoris_from_json(js) == films)

try:
    Film("X", "Y", 2000, 11)
except ValueError as e:
    print("Erreur:", e)
