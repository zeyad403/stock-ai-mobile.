# STOCK AI — version mobile

Application web mobile Flask avec interface PWA et portefeuille de démonstration.

## Déploiement Render
- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app --bind 0.0.0.0:$PORT`
- Le fichier `render.yaml` contient déjà ces réglages.

## Lancer en local
`pip install -r requirements.txt` puis `python app.py`.

Cette version est une démonstration éducative : elle ne passe aucun ordre et ne fournit pas de cotations boursières en temps réel. Ne pas saisir de données confidentielles.
