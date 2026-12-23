# ProManager

ProManager est une application console de suivi de demandes. Le projet conserve une version initiale (V0) et une version organisée autour d'objets métier (V1).

## Prérequis

- Python 3.10 ou supérieur
- Bibliothèque standard uniquement pour V0, V1 et V2 console
- Pour l'API web V3 : `fastapi>=0.115,<1`, `pydantic>=2,<3`, `uvicorn`

Pour créer et activer l'environnement virtuel sous PowerShell, puis installer les dépendances V3 :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install "fastapi>=0.115,<1" "pydantic>=2,<3" uvicorn
```

## Lancer les versions

```powershell
python app.py                                 # V0 : demandes stockées dans des dictionnaires
python app_v1.py                              # V1 : objets Utilisateur, Demande et Gestionnaire (en mémoire)
python -m promanager.console                  # V2 : package promanager avec persistance SQLite (initialise la base)
python -m uvicorn promanager.api:app --reload # V3 : API FastAPI et page web de suivi
```

En V3, après initialisation de la base (via `python -m promanager.console`) et démarrage d'Uvicorn :
- Page de suivi web : `http://127.0.0.1:8000/`
- Documentation interactive Swagger UI : `http://127.0.0.1:8000/docs`
- État du service : `http://127.0.0.1:8000/sante`

La V1 et la V2 permettent de créer, lister, rechercher, affecter et clôturer des demandes (la V2 ajoute la suppression avec confirmation). Un titre doit contenir au moins cinq caractères. La priorité doit être `Basse`, `Normale` ou `Haute`. Les utilisateurs de démonstration sont Awa (demandeuse) et Moussa (responsable).

## Persistance (V2)

- **Emplacement de la base** : `promanager.sqlite3` à la racine du dépôt (créé automatiquement au lancement via `promanager/base.py`, ignoré par Git).
- **Résultat de la recette après redémarrage** :
  - La création de `#1 Réparer le réseau [Haute]` est conservée après fermeture et relance de `python -m promanager.console`.
  - Une clôture immédiate sur une demande `Nouvelle` est refusée (`Seule une demande en cours est clôturable`).
  - Après affectation à `Moussa` et redémarrage, la recherche restitue `#1 Réparer le réseau [Haute] En cours / Responsable : Moussa`.
  - Après clôture et redémarrage, la recherche restitue `#1 Réparer le réseau [Haute] Clôturée / Responsable : Moussa`.
  - Un titre invalide (`abc`) est refusé sans être enregistré en base ; la suppression après confirmation (`oui`) retire bien la demande tout en conservant les autres enregistrements.

## Vérifier les règles métier

```powershell
python verification_v1.py
```

Le script contrôle la création et les identifiants, la recherche, les priorités, l'affectation à un responsable et les transitions de statut. Résultat attendu : `Tous les contrôles V1 réussissent`.

## Limites

Les versions V0 (`app.py`) et V1 (`app_v1.py`) conservent les demandes uniquement en mémoire. La V2 (`python -m promanager.console`) assure la persistance dans SQLite, mais ne fournit ni authentification ni gestion interactive des utilisateurs.
