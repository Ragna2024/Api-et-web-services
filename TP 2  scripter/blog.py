
import requests
import sys

BASE_URL = "https://jsonplaceholder.typicode.com"

# En-tête HTTP demandé dans le TP
HEADERS = {
    "Content-Type": "application/json; charset=UTF-8"
}

# Vérifier les arguments reçus
if len(sys.argv) < 3:
    print("Commande incorrecte")
    sys.exit()

commande = sys.argv[1]

# LIRE UN ARTICLE
if commande == "lire":

    post_id = sys.argv[2]

    reponse = requests.get(
        f"{BASE_URL}/posts/{post_id}",
        headers=HEADERS,
        timeout=2
    )

    print(reponse.json())

# CREER UN ARTICLE
elif commande == "creer":

    if len(sys.argv) < 4:
        print("Usage : python blog.py creer \"Titre\" \"Contenu\"")
        sys.exit()

    article = {
        "title": sys.argv[2],
        "body": sys.argv[3],
        "userId": 1
    }

    reponse = requests.post(
        f"{BASE_URL}/posts",
        json=article,
        headers=HEADERS,
        timeout=2
    )
    print("En-têtes envoyés :", reponse.request.headers)
    print("Code HTTP :", reponse.status_code)
    print("Article créé :", reponse.json())

# MODIFIER UN ARTICLE
elif commande == "modifier":

    if len(sys.argv) < 4:
        print("Usage : python blog.py modifier 5 \"Nouveau titre\"")
        sys.exit()

    post_id = sys.argv[2]

    modification = {
        "title": sys.argv[3]
    }

    reponse = requests.patch(
        f"{BASE_URL}/posts/{post_id}",
        json=modification,
        headers=HEADERS,
        timeout=2
    )

    print("Code HTTP :", reponse.status_code)
    print("Article modifié :", reponse.json())

# SUPPRIMER UN ARTICLE
elif commande == "supprimer":

    post_id = sys.argv[2]
    

    reponse = requests.delete(
        f"{BASE_URL}/posts/{post_id}",
        headers=HEADERS,
        timeout=2
    )


    
    print("Code HTTP :", reponse.status_code)
    print("Réponse :", reponse.text)
    

else:
    print("Commande inconnue")
