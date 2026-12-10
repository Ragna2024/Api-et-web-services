
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# QUESTION 1 : Créer un nouvel article avec POST

nouvel_article = {
    "title": "Mon premier article",
    "body": "Ceci est le contenu de mon premier article.",
    "userId": 1
}

# Envoyer l'article à l'API
reponse = requests.post(
    f"{BASE_URL}/posts",
    json=nouvel_article
)

# Convertir la réponse en JSON
article_cree = reponse.json()

# Afficher les résultats
print("Code HTTP :", reponse.status_code)
print("Article créé :", article_cree)
print("Identifiant attribué :", article_cree["id"])


# QUESTION 2A : Remplacer un article avec PUT

article_modifie = {
    "title": "Mon nouvel article"
}

reponse_put = requests.put(
    f"{BASE_URL}/posts/1",
    json=article_modifie
)

print("\nMODIFICATION AVEC PUT")
print("Code HTTP :", reponse_put.status_code)
print("Réponse :", reponse_put.json())


# QUESTION 2B : Modifier uniquement le titre avec PATCH

modification = {
    "title": "Titre modifié avec PATCH"
}

reponse_patch = requests.patch(
    f"{BASE_URL}/posts/1",
    json=modification
)

print("\nMODIFICATION AVEC PATCH")
print("Code HTTP :", reponse_patch.status_code)
print("Réponse :", reponse_patch.json())

#C. Comparer les deux méthodes

#Avec PUT, on remplace entièrement la ressource. Si on envoie uniquement le titre, 
# les autres champs comme body et userId disparaissent de la représentation de l'article.
#Avec PATCH, on modifie uniquement le titre. Les autres informations de l'article sont conservées.
#La différence principale est donc que PUT remplace une ressource entière tandis 
#que PATCH effectue une modification partielle.


# QUESTION 3 : Supprimer un article avec DELETE

reponse_delete = requests.delete(
    f"{BASE_URL}/posts/1"
)

print("\nSUPPRESSION DE L'ARTICLE")
print("Code HTTP :", reponse_delete.status_code)
print("Corps de la réponse :", reponse_delete.text)
