from modeles import Utilisateur
from gestionnaire import Gestionnaire


def refuse(action):
    try:
        action()
    except ValueError:
        return
    raise AssertionError("Une ValueError était attendue")


gestion = Gestionnaire()
demandeur = Utilisateur(1, "Awa")
responsable = Utilisateur(2, "Moussa", "responsable")
demande = gestion.creer("Incident réseau", demandeur, "Haute")
assert demande.id == 1 and demande.statut == "Nouvelle"

refuse(lambda: gestion.creer("", demandeur))
deuxieme = gestion.creer("Ampoule défectueuse", demandeur)
assert deuxieme.id == 2  # Une création refusée ne consomme pas d'identifiant.

refuse(lambda: gestion.obtenir(99))
refuse(lambda: gestion.affecter(1, demandeur))
refuse(lambda: gestion.cloturer(1))

gestion.affecter(1, responsable)
assert demande.responsable is responsable
assert demande.statut == "En cours"
gestion.cloturer(1)
assert demande.statut == "Clôturée"

refuse(lambda: gestion.cloturer(1))
refuse(lambda: gestion.affecter(1, responsable))
refuse(lambda: setattr(demande, "priorite", "Urgente"))
assert len(gestion.filtrer("Haute")) == 1
assert len(Gestionnaire().lister()) == 0

print("Tous les contrôles V1 réussissent")
