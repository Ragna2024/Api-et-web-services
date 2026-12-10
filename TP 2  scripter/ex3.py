
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# Récupérer toutes les ressources
reponse_users = requests.get(f"{BASE_URL}/users")
utilisateurs = reponse_users.json()

reponse_posts = requests.get(f"{BASE_URL}/posts")
articles = reponse_posts.json()

reponse_comments = requests.get(f"{BASE_URL}/comments")
commentaires = reponse_comments.json()


# QUESTION 1 : Afficher les informations d'un article

def afficher_article(post_id):

    # Rechercher l'article demandé
    article = None

    for p in articles:
        if p["id"] == post_id:
            article = p
            break

    # Vérifier que l'article existe
    if article is None:
        print("Article introuvable")
        return

    # Rechercher son auteur
    auteur = None

    for u in utilisateurs:
        if u["id"] == article["userId"]:
            auteur = u
            break

    # Compter les commentaires de cet article
    nombre_commentaires = 0

    for c in commentaires:
        if c["postId"] == post_id:
            nombre_commentaires += 1

    # Afficher les informations
    print("Titre   :", article["title"])
    print("Auteur  :", auteur["name"])
    print("Comment.:", nombre_commentaires)


# Tester la fonction avec l'article 1
print("INFORMATIONS DE L'ARTICLE 1")

afficher_article(1)


# QUESTION 2 : Trouver l'utilisateur ayant reçu le plus de commentaires

# Créer un dictionnaire pour compter les commentaires par utilisateur
commentaires_par_user = {}

# Initialiser le compteur pour chaque utilisateur
for utilisateur in utilisateurs:
    commentaires_par_user[utilisateur["id"]] = 0

# Parcourir tous les commentaires
for commentaire in commentaires:

    # Récupérer l'identifiant de l'article commenté
    post_id = commentaire["postId"]

    # Rechercher l'article correspondant
    for article in articles:

        if article["id"] == post_id:

            # Récupérer l'identifiant de l'auteur
            user_id = article["userId"]

            # Ajouter un commentaire au compteur de cet utilisateur
            commentaires_par_user[user_id] += 1

            break

# Trouver l'utilisateur ayant le plus de commentaires
meilleur_user_id = max(
    commentaires_par_user,
    key=commentaires_par_user.get
)

# Retrouver son nom
for utilisateur in utilisateurs:
    if utilisateur["id"] == meilleur_user_id:
        meilleur_nom = utilisateur["name"]
        break

# Afficher le résultat
print("\nUTILISATEUR AYANT LE PLUS DE COMMENTAIRES")
print("Nom :", meilleur_nom)
print("Total de commentaires :", commentaires_par_user[meilleur_user_id])


# QUESTION 3 : Domaines des e-mails des commentateurs
# Pour les articles de l'utilisateur numéro 1

# Créer un ensemble pour éviter les doublons
domaines = set()

# Parcourir tous les articles
for article in articles:

    # Vérifier si l'article appartient à l'utilisateur 1
    if article["userId"] == 1:

        post_id = article["id"]

        # Rechercher les commentaires de cet article
        for commentaire in commentaires:

            if commentaire["postId"] == post_id:

                # Récupérer l'adresse e-mail
                email = commentaire["email"]

                # Extraire le domaine après le @
                domaine = email.split("@")[1]

                # Ajouter le domaine à l'ensemble
                domaines.add(domaine)

# Trier les domaines par ordre alphabétique
domaines_tries = sorted(domaines)

# Afficher les résultats
print("\nDOMAINES DES COMMENTATEURS DE L'UTILISATEUR 1")

for domaine in domaines_tries:
    print(domaine)

# QUESTION 4 : Optimisation

# Chaque route est appelée une seule fois :
# - /users : 1 requête
# - /posts : 1 requête
# - /comments : 1 requête

# Total : 3 requêtes HTTP
print("\nNombre total de requêtes HTTP : 3")