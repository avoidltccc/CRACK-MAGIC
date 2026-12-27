# CRACK MAGIC

Outil d'analyse et de patch de fichiers en Python, interface CMD animée (ASCII coloré, boîte animée, glitch intro) avec le portrait Einstein intégré.

## Utilisation

```bash
python crack_magic.py
```

Menu :
- **[01] Cracker un fichier** — analyser/patcher un exécutable ou script (PE, PyInstaller, .pyc, zip…).
- **[02] Ajouter un outil** — enregistrer un script/exe pour le lancer depuis le menu.
- **[03] Ouvrir un outil** — lancer un outil enregistré.

Navigation : flèches ↑ ↓ ou W/S, Entrée pour valider, Échap pour revenir.

## Contenu

- `crack_magic.py` — tout-en-un : interface, cracker, gestion d'outils, portrait Einstein intégré (aucune image externe).
- `README.md`

## Prérequis

- Windows, Python 3. Les dépendances (`colorama`, `requests`, `beautifulsoup4`, `pyinstxtractor`, `uncompyle6`, `decompyle3`) s'installent automatiquement au premier lancement.

## Crédits

Bannière et concept d'origine : **@439K** — ajout portrait Einstein + packaging single-file.
