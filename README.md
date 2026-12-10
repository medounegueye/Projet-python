# ProManager

ProManager est une application console de suivi de demandes. Le projet conserve une version initiale (V0) et une version organisée autour d'objets métier (V1).

## Prérequis

- Python 3
- Aucune bibliothèque externe : le projet utilise uniquement la bibliothèque standard.

Pour créer et activer l'environnement virtuel sous PowerShell :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

## Lancer les versions

```powershell
python app.py       # V0 : demandes stockées dans des dictionnaires
python app_v1.py    # V1 : objets Utilisateur, Demande et Gestionnaire
```

La V1 permet de créer, lister, rechercher, affecter et clôturer des demandes. Un titre doit contenir au moins cinq caractères. La priorité doit être `Basse`, `Normale` ou `Haute`. Les utilisateurs de démonstration sont Awa (demandeuse) et Moussa (responsable).

## Vérifier les règles métier

```powershell
python verification_v1.py
```

Le script contrôle la création et les identifiants, la recherche, les priorités, l'affectation à un responsable et les transitions de statut. Résultat attendu : `Tous les contrôles V1 réussissent`.

## Limites

Les demandes sont conservées uniquement en mémoire. Elles disparaissent lorsque l'application se ferme. La V1 ne fournit ni authentification ni gestion interactive des utilisateurs.
