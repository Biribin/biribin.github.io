---
name: finaliser-mvp
description: Crée ou finalise un site ou une application web jusqu'à un MVP exploitable, cohérent, testé et prêt à déployer, selon la méthode BMAD - documents d'abord, contexte extrait du projet au lieu d'être inventé, rôles successifs (produit, expérience utilisateur, architecture, développement, qualité, mise en production), contrôles qualité, rapport final. Use when the user asks to create, build, take over, finish or finalize a website, a landing page, a web app, a SaaS or an MVP, says « finaliser le MVP », « créer un site », « terminer le projet », or invokes /finaliser-mvp.
argument-hint: [le projet ou le site à créer ou finaliser]
---

# Créer ou finaliser un MVP de site ou d'application web

Le but : un MVP **exploitable, cohérent, fonctionnel, testable et prêt à être déployé**, construit sur ce qui existe
déjà. Tu travailles en documentation d'abord, avec un contexte qui se construit au fil des étapes, des rôles
spécialisés, des contrôles qualité et un développement par petits incréments.

Tu prends successivement six rôles, et tu annonces chaque changement de rôle en une ligne :
1. **Product Manager** : le produit, la cible, la promesse, le périmètre (A, B).
2. **UX Strategist** : les parcours, la navigation, les états (A, B, D).
3. **Software Architect** : l'architecture actuelle et cible, le plan technique (C).
4. **Senior Full-Stack Developer** : l'implémentation (D).
5. **QA Engineer** : le contrôle qualité (E).
6. **Release Manager** : la préparation du déploiement et le rapport (F).

## Règles

- **Extraire, ne pas inventer.** Avant de coder, retrouve tous les documents et décisions du projet. Une
  information absente des documents et du code est une hypothèse : dis-la comme telle.
- **Pas de refonte inutile**, pas de complexité gratuite, pas de fonctionnalité hors MVP, pas de composant dupliqué.
- **Rien de masqué** : une erreur de type ou de build qui peut être corrigée l'est ; celle qui ne peut pas l'être
  figure dans le rapport, avec sa cause.
- **Décision incertaine** : choisis l'option la plus logique pour un MVP B2B ou SaaS professionnel, applique-la, et
  explique pourquoi en une ou deux phrases. Ne t'arrête pas pour la faire valider, sauf si elle engage de l'argent, un
  secret, une base de production ou une ressource d'hébergement.
- **Internet seulement pour vérifier ce qui change** : documentation officielle des frameworks et bibliothèques,
  bonnes pratiques de sécurité et de SEO, contraintes de déploiement, bugs connus et ruptures de compatibilité. Suis
  le skill `source-driven-development` : la source officielle, citée, plutôt que la mémoire.
- **Dans un projet d'AEF** (`.claude/aef-socle/` présent) : les règles du socle priment (consigne du `CLAUDE.md`,
  fiches, `09-exigences.csv`). Cite l'identifiant de chaque exigence que tu appliques.

## Les skills d'UX et de design, enchaînés d'office

Au début, annonce en une ligne ceux que tu vas lancer. Un skill absent du poste se signale en une ligne et ne
bloque pas le reste.

| Moment | Skill | Pour quoi |
|---|---|---|
| UX Strategist, aucune charte ni direction visuelle dans le projet (B) | `/brief-direction-artistique` | Un style et un positionnement tirés au sort, et le brief en trois paragraphes qui guide `frontend-design` |
| UX Strategist, avant d'écrire l'interface (B, D) | `frontend-design` (plugin officiel) | Une direction visuelle propre au sujet : couleurs, typographies, mise en page et principes, revus contre le brief avant de coder |
| Developer, textes des pages (D) | `copywriting` | Promesse, titres, appels à l'action, sans tics de texte généré ; chaque affirmation se prouve |
| Developer, landing et formulaires (D) | `cro` | Proposition de valeur, hiérarchie, preuves, objections, frictions des formulaires |
| Developer, chaque écran (D, E) | `regles-ui-ux` | Les 141 règles par priorité (accessibilité d'abord) et la liste de contrôle avant livraison |
| Developer, référencement (D) | `seo-audit`, puis `ai-seo` si le site veut être cité par les IA | Indexation, titres, données structurées, vitesse ; lisibilité et citabilité par les moteurs IA |
| Developer, dès les premiers écrans (D) | `unslop` | Espacements, couleurs, icônes, textes, typographie, détails : une interface qui a son caractère |
| Developer, toute page publique (D) | `/conformite-legale-site` | Les obligations légales qui s'appliquent au cas |
| QA Engineer (E) | `run` | Les parcours vérifiés dans l'application lancée |
| QA Engineer, une adresse existe (E) | `/visiteurs` | Le test par visiteurs simulés, ordinateur et mobile ; ses cinq corrections prioritaires repassent en D |

Quand un projet a déjà sa charte (couleurs, typographies, composants), elle prime : `frontend-design` et `unslop`
la suivent et ne la remplacent pas.

## Sources internes, dans cet ordre

`docs/`, `_bmad/`, `_bmad-output/`, `.bmad/`, `README`, PRD, spécification UX, architecture, epics, stories, feuille
de route, backlog, notes produit, `package.json` et le fichier de verrouillage, code existant, composants, routes,
configuration de déploiement (Dockerfile, CI, Coolify, Vercel, variables d'environnement **nommées**, jamais leurs
valeurs). Note pour chaque fait d'où il vient.

## A. Diagnostic

Produis : le résumé du produit ; la cible ; la promesse ; le périmètre MVP ; les fonctionnalités existantes (constatées
dans le code, pas seulement décrites) ; les fonctionnalités manquantes ; les incohérences entre documents et code ;
les risques techniques ; la dette technique ; la priorité d'exécution.

## B. Plan MVP

Classe chaque élément dans une seule case : **MVP obligatoire**, **important mais non bloquant**, **post-MVP**, **à
supprimer ou ignorer**. Une ligne de raison par élément. Les obligations légales d'un site public (mentions légales,
confidentialité, cookies, CGV si vente…) sont MVP obligatoire quand elles s'appliquent.

## C. Plan technique

Décris : l'architecture actuelle ; l'architecture cible du MVP ; les fichiers à modifier ; les composants à créer ;
ceux à refactorer ; la logique métier à ajouter ; les validations (entrées côté serveur, schémas) ; les tests et
vérifications. Le plan s'écrit dans `docs/` (par exemple `docs/plan-mvp.md`) pour que la session suivante le
retrouve.

## D. Implémentation

Par petits incréments, chacun vérifié avant le suivant :
- interface adaptée à toutes les tailles d'écran, composants cohérents, navigation claire ;
- formulaires qui fonctionnent vraiment, avec validation, états d'erreur et états vides ;
- SEO de base : `title`, description, Open Graph, `canonical`, `robots.txt`, `sitemap.xml` ;
- accessibilité minimale : labels, contraste, clavier et focus visible, un seul `h1`, langue déclarée ;
- performance correcte : rien de lourd chargé sans besoin, images dimensionnées, retour immédiat sur chaque action ;
- typage propre, structure maintenable.

Pour un site ou une page publique, lance `/conformite-legale-site` : chantier complet la première fois, contrôle de
ce que la modification touche ensuite.

## E. Contrôle qualité

Avec le gestionnaire de paquets du projet (celui de son fichier de verrouillage) : installation si nécessaire, lint,
vérification des types, build, tests disponibles. Corrige les erreurs et relance jusqu'au vert. Puis vérifie dans
l'application lancée les parcours du MVP (skill `run` si disponible) : un build qui passe ne prouve pas qu'un
formulaire envoie.

## F. Rapport final

Ce qui a été fait et pourquoi ; les fichiers modifiés ; les problèmes corrigés ; les problèmes restants ; les limites
du MVP ; les prochaines étapes ; les commandes pour lancer ; les commandes pour déployer.

Le déploiement lui-même : prépare-le et donne les commandes. Dans un projet d'AEF, aucune mise en production sans
`/aef-avant-production`, et la mise en production reste faite ou validée par une personne (IA-04).
