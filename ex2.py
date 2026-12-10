
import requests

# URL de base de l'API
BASE_URL = "https://jsonplaceholder.typicode.com"

# Récupérer les tâches terminées de l'utilisateur 5
reponse = requests.get(
    f"{BASE_URL}/todos",
    params={"userId": 5, "completed": "true"}
)

# Afficher l'URL réellement appelée
print("URL appelée :", reponse.url)

# Afficher le code HTTP
print("Code HTTP :", reponse.status_code)

# Afficher les tâches récupérées
print("Tâches récupérées :", reponse.json())


# QUESTION 2 : Compter les tâches de l'utilisateur 5

reponse = requests.get(
    f"{BASE_URL}/todos",
    params={"userId": 5}
)

# Récupérer les tâches
taches = reponse.json()

# Initialiser les compteurs
terminees = 0
non_terminees = 0

# Parcourir les tâches
for tache in taches:
    if tache["completed"] == True:
        terminees += 1
    else:
        non_terminees += 1

# Afficher les résultats
print("\nTâches de l'utilisateur 5 :")
print("Tâches terminées :", terminees)
print("Tâches non terminées :", non_terminees)
print("Total :", len(taches))


# QUESTION 3 - METHODE A
# Une requête HTTP pour chaque utilisateur

import time

print("\nMETHODE A : 10 requêtes HTTP")

# Enregistrer le début du chronomètre
debut = time.time()

# Parcourir les 10 utilisateurs
for user_id in range(1, 11):

    # Récupérer les tâches de l'utilisateur
    reponse = requests.get(
        f"{BASE_URL}/todos",
        params={"userId": user_id}
    )

    taches = reponse.json()

    # Compter les tâches terminées
    terminees = 0

    for tache in taches:
        if tache["completed"] == True:
            terminees += 1

    # Calculer le pourcentage
    pourcentage = (terminees / len(taches)) * 100

    print(f"Utilisateur {user_id} : {pourcentage:.1f}%")

# Calculer le temps écoulé
temps_a = time.time() - debut

print("Temps méthode A :", temps_a, "secondes")


# QUESTION 3 - METHODE B
# Une seule requête HTTP pour tous les utilisateurs

print("\nMETHODE B : une seule requête HTTP")

# Enregistrer le début du chronomètre
debut = time.time()

# Récupérer toutes les tâches
reponse = requests.get(f"{BASE_URL}/todos")
toutes_les_taches = reponse.json()

# Créer un dictionnaire pour regrouper les tâches
groupes = {}

# Parcourir toutes les tâches
for tache in toutes_les_taches:

    user_id = tache["userId"]

    # Créer le groupe si nécessaire
    if user_id not in groupes:
        groupes[user_id] = {
            "total": 0,
            "terminees": 0
        }

    # Compter le nombre total de tâches
    groupes[user_id]["total"] += 1

    # Compter les tâches terminées
    if tache["completed"] == True:
        groupes[user_id]["terminees"] += 1

# Calculer et afficher les pourcentages
for user_id in sorted(groupes):

    total = groupes[user_id]["total"]
    terminees = groupes[user_id]["terminees"]

    pourcentage = (terminees / total) * 100

    print(f"Utilisateur {user_id} : {pourcentage:.1f}%")

# Calculer le temps écoulé
temps_b = time.time() - debut

print("Temps méthode B :", temps_b, "secondes")

# Comparer les deux méthodes
print("\nCOMPARAISON DES TEMPS")
print(f"Méthode A : {temps_a:.4f} secondes")
print(f"Méthode B : {temps_b:.4f} secondes")
