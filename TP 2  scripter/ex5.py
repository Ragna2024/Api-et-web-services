import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

BASE_URL = "https://jsonplaceholder.typicode.com"

session = requests.Session()

retries = Retry(
    total=3,
    backoff_factor=1,
    status_forcelist=[500, 502, 503, 504],
    allowed_methods=["GET"]
)

adapter = HTTPAdapter(max_retries=retries)
session.mount("https://", adapter)

reponse = requests.get(f"{BASE_URL}/posts/1")

try:
    reponse.raise_for_status()
    print("Requête réussie !")
    print(reponse.json())

except requests.exceptions.HTTPError as erreur:
    print("Erreur HTTP :", erreur)


print("\n--- Test erreur 404 ---")

reponse = requests.get(f"{BASE_URL}/posts/9999")

try:
    reponse.raise_for_status()
    print(reponse.json())

except requests.exceptions.HTTPError as erreur:
    print("Erreur HTTP :", erreur)
    print("Code HTTP :", reponse.status_code)

print("\n--- Test problème de connexion ---")

try:
    reponse = requests.get(
        "https://site-inexistant-123456.com",
        timeout=5
    )
    reponse.raise_for_status()
    print(reponse.json())

except requests.exceptions.ConnectionError as erreur:
    print("Erreur de connexion :", erreur)

except requests.exceptions.Timeout:
    print("La requête a dépassé le délai autorisé.")


print("\n--- Test Retry ---")

try:
    reponse = session.get(f"{BASE_URL}/posts/1", timeout=5)
    reponse.raise_for_status()
    print("Requête réussie après configuration Retry !")
    print("Code HTTP :", reponse.status_code)

except requests.exceptions.RequestException as erreur:
    print("Erreur :", erreur)