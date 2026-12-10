# TPs API REST

## TP 1 – API TMDB (Postman)

Documentation de l'API TMDB réalisée avec Postman.

- [Consulter la documentation Postman](https://documenter.getpostman.com/view/60815087/2sBYPy1WYQ)
- La clé API n'est pas incluse : elle est à renseigner dans la variable `api_key` de l'environnement Postman.

## TP 2 – Scripter avec une API REST (JSONPlaceholder)

Scripts Python utilisant `requests` sur https://jsonplaceholder.typicode.com (API gratuite, sans clé).

| Fichier | Contenu |
|---------|---------|
| `ex1.py` | Première requête GET, liste des utilisateurs |
| `ex2.py` | Paramètres de requête et filtrage |
| `ex3.py` | Combinaison de plusieurs ressources |
| `ex4.py`, `blog.py` | POST / PUT / PATCH / DELETE, client en ligne de commande |
| `ex5.py` | Gestion des erreurs (404, réseau, timeout, nouvelles tentatives) |
| `api.py`, `rapport.py` | Mini-projet : rapport d'activité (CSV et JSON) |

### Utilisation

```bash
pip install requests
python ex1.py
python rapport.py
```
