# Registre des décisions de sécurité

*Exigé par le socle AEF (GOU-04, SEC-03) : un contrôle qu'on choisit de ne pas faire est une décision écrite, avec sa
raison, le risque accepté et sa date de réexamen. Une décision non réexaminée à sa date redevient une lacune.*

## D-01 — SEC-27 (les 20 attaques en tests) sans objet

- **Date** : 07/12/2026
- **Décision** : pas de batterie `tests/securite-20-attaques.test.ts` dans ce dépôt. Il ne contient aucun code
  serveur, aucun formulaire traité côté serveur, aucune route d'API : un site statique servi par GitHub Pages, avec du JavaScript exécuté dans le navigateur seulement.
- **Alternative écartée** : poser la batterie avec tous ses blocs en « surface absente ». Elle ne testerait rien
  que la lecture de ce registre ne dise déjà, et donnerait l'illusion d'un contrôle.
- **Risque accepté** : aucun code de ce dépôt ne reçoit d'entrée venue de dehors côté serveur ; le risque restant
  est celui des fichiers publiés eux-mêmes (secrets, données personnelles), couvert par la recherche de secrets et la
  garde des données au commit (SEC-25).
- **Échéance de réexamen** : 07/03/2027, ou plus tôt, dès que le site reçoit un formulaire traité côté serveur, appelle une API à lui, ou affiche une donnée venue d'un tiers — la batterie se pose alors avec
  `/aef-tests-securite` dans la même pull request.
- **Qui décide** : Lineo (demande du 07/12/2026 d'appliquer SEC-27 à tous les dépôts).
