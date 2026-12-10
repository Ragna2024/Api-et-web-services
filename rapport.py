import json
import csv
from api import recuperer_donnees

# Récupération des données depuis l'API
utilisateurs = recuperer_donnees("users")
articles = recuperer_donnees("posts")
commentaires = recuperer_donnees("comments")

print("Données récupérées avec succès !")
print("Nombre d'utilisateurs :", len(utilisateurs))
print("Nombre d'articles :", len(articles))
print("Nombre de commentaires :", len(commentaires))

# Nombre d'articles par utilisateur
articles_par_utilisateur = {}

for utilisateur in utilisateurs:
    articles_par_utilisateur[utilisateur["id"]] = 0

for article in articles:
    user_id = article["userId"]
    articles_par_utilisateur[user_id] += 1

print("\n--- Articles par utilisateur ---")

for user_id, nombre in articles_par_utilisateur.items():
    nom = next(
        utilisateur["name"]
        for utilisateur in utilisateurs
        if utilisateur["id"] == user_id
    )
    print(nom, ":", nombre, "articles")

# Nombre de commentaires par article
commentaires_par_article = {}

for article in articles:
    commentaires_par_article[article["id"]] = 0

for commentaire in commentaires:
    post_id = commentaire["postId"]
    commentaires_par_article[post_id] += 1

print("\n--- Commentaires par article ---")

for post_id, nombre in commentaires_par_article.items():
    print("Article", post_id, ":", nombre, "commentaires")

# Export CSV : articles par utilisateur
with open("articles_par_utilisateur.csv", "w", newline="", encoding="utf-8") as fichier:
    writer = csv.writer(fichier)

    writer.writerow(["user_id", "nom_utilisateur", "nombre_articles"])

    for user_id, nombre in articles_par_utilisateur.items():
        nom = next(
            utilisateur["name"]
            for utilisateur in utilisateurs
            if utilisateur["id"] == user_id
        )

        writer.writerow([user_id, nom, nombre])

print("\nFichier CSV créé : articles_par_utilisateur.csv")

# Export JSON : commentaires par article
with open("commentaires_par_article.json", "w", encoding="utf-8") as fichier:
    json.dump(
        commentaires_par_article,
        fichier,
        indent=4,
        ensure_ascii=False
    )

print("Fichier JSON créé : commentaires_par_article.json")