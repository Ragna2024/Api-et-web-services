
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# QUESTION 1 : Première requête GET
reponse = requests.get(f"{BASE_URL}/users/1")

print("Code HTTP :", reponse.status_code)
print("Données reçues :", reponse.json())
print("Type Python :", type(reponse.json()))

# QUESTION 2 : Afficher les informations demandées
utilisateur = reponse.json()

print("\nInformations de l'utilisateur :")
print("Nom :", utilisateur["name"])
print("Email :", utilisateur["email"])
print("Ville :", utilisateur["address"]["city"])



# QUESTION 3 : Créer une fonction pour récupérer un utilisateur

def get_user(user_id):
    # Envoyer une requête GET avec l'identifiant demandé
    reponse = requests.get(f"{BASE_URL}/users/{user_id}")

    # Convertir la réponse en dictionnaire Python
    utilisateur = reponse.json()

    # Retourner les informations de l'utilisateur
    return utilisateur


# Tester la fonction
print("\nTest de la fonction get_user :")

utilisateur = get_user(2)

print("Nom :", utilisateur["name"])
print("Email :", utilisateur["email"])
print("Ville :", utilisateur["address"]["city"])


# QUESTION 4 : Récupérer tous les utilisateurs

reponse = requests.get(f"{BASE_URL}/users")

# Convertir la réponse JSON en liste Python
utilisateurs = reponse.json()

# Afficher chaque utilisateur
print("\nListe de tous les utilisateurs :")

for utilisateur in utilisateurs:
    print(
        f"[{utilisateur['id']}] "
        f"{utilisateur['name']} - "
        f"{utilisateur['company']['name']}"
    )
