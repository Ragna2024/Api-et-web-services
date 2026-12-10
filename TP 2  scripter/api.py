import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def recuperer_donnees(endpoint):
    url = f"{BASE_URL}/{endpoint}"

    reponse = requests.get(url, timeout=5)
    reponse.raise_for_status()

    return reponse.json()

if __name__ == "__main__":
    utilisateurs = recuperer_donnees("users")

    print("Nombre d'utilisateurs :", len(utilisateurs))
    print("Premier utilisateur :", utilisateurs[0]["name"])