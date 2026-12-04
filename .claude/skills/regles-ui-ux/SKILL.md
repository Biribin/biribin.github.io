---
name: regles-ui-ux
description: Les règles d'interface et d'expérience utilisateur à appliquer et à vérifier sur un écran, une page ou un composant - accessibilité, zones tactiles, performance perçue, choix du style, mise en page adaptative, typographie et couleurs, animations, formulaires, navigation, graphiques - classées par priorité, avec la liste de contrôle avant livraison. Use when designing, building, reviewing or fixing a UI (page, component, form, navigation, dark mode, responsive layout), before delivering any screen, or inside /finaliser-mvp at the implementation and QA steps.
---

> **Provenance** : les deux fichiers de `references/` viennent de `nextlevelbuilder/ui-ux-pro-max-skill@11ca2b3`
> (`.claude/skills/ui-ux-pro-max/references/`), licence MIT © 2024 Next Level Builder, voir `THIRD_PARTY_NOTICES.md`.
> **Adapté pour le socle AEF le 27/11/2026** : seules les règles écrites sont reprises. Le script de recherche, ses
> données (3,9 Mo) et ses aperçus ne le sont pas : les aperçus chargent leurs polices depuis Google, ce que
> `/conformite-legale-site` (point 8) interdit. Les renvois des références à une recherche `--domain …` ou à
> `data/*.csv` ne s'appliquent donc pas ici : la règle écrite suffit.

# Règles d'interface et d'expérience utilisateur

## Quand

Dès qu'une tâche change ce qu'on voit, ce qu'on ressent, ce qui bouge ou ce qu'on touche : nouvelle page, composant,
formulaire, navigation, thème sombre, adaptation mobile, revue d'écran. Pas pour une logique serveur sans effet visible.

La charte d'un projet (couleurs, typographies, composants existants) prime : ces règles en vérifient la qualité, elles
ne la remplacent pas. Dans `/finaliser-mvp`, elles servent à l'étape D (implémentation) et à l'étape E (contrôle).

## Par ordre de priorité

| Priorité | Catégorie | Impact | À avoir | À éviter |
|---|---|---|---|---|
| 1 | Accessibilité | Critique | Contraste 4,5:1, texte alternatif, navigation au clavier, libellés ARIA | Retirer le contour de focus, bouton icône sans libellé |
| 2 | Toucher et interaction | Critique | Zone de 44 × 44 px au moins, 8 px entre deux cibles, retour pendant le chargement | Tout reposer sur le survol, changement d'état instantané (0 ms) |
| 3 | Performance | Élevé | WebP ou AVIF, chargement différé, place réservée (CLS < 0,1) | Mise en page qui saute |
| 4 | Choix du style | Élevé | Style adapté au type de produit, cohérence, icônes SVG | Mélanger plat et relief au hasard, émojis comme icônes |
| 5 | Mise en page adaptative | Élevé | Mobile d'abord, balise viewport, pas de défilement horizontal | Largeurs fixes en px, zoom désactivé |
| 6 | Typographie et couleur | Moyen | Base 16 px, interligne 1,5, couleurs nommées par leur rôle | Texte courant < 12 px, gris sur gris, couleurs en dur dans les composants |
| 7 | Animation | Moyen | Durée selon le contexte, mouvement qui a un sens, `prefers-reduced-motion` respecté | Une seule durée pour tout, animer largeur et hauteur |
| 8 | Formulaires et retours | Moyen | Libellés visibles, erreur à côté du champ, texte d'aide, champs dévoilés au besoin | Libellé seulement en texte indicatif, erreurs seulement en haut |
| 9 | Navigation | Élevé | Retour prévisible, barre du bas ≤ 5 entrées, liens profonds | Menu surchargé, retour cassé |
| 10 | Graphiques et données | Faible | Légendes, infobulles, couleurs accessibles | Information portée par la seule couleur |

Commence par la priorité 1 et descends. Une règle de priorité haute non tenue se corrige avant une règle plus basse.

## Le détail

- `references/quick-reference.md` : les 141 règles, catégorie par catégorie, avec leur raison. À lire pour une
  revue d'écran ou quand le tableau ne suffit pas.
- `references/pro-rules.md` : icônes, retours tactiles, contrastes en mode clair et sombre, espacements, et **la
  liste de contrôle avant livraison**, la seule à suivre.

## Avant de livrer un écran

Déroule la liste de `references/pro-rules.md` (section « Pre-Delivery Checklist ») sur l'écran réel, en mode clair
et sombre s'il existe, sur mobile et sur ordinateur. Rends les points non tenus avec leur correction, ou la raison
de les laisser. Dans un projet d'AEF, la performance se mesure aussi selon la fiche 6 (PERF-19, PERF-33).
