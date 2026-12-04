---
name: brief-direction-artistique
description: Écrit le prompt de création d'une landing page d'une seule page, en exactement trois paragraphes, à partir d'un style de design et d'un positionnement tirés vraiment au sort - émotions, hiérarchie visuelle, typographie, animations, parcours de défilement, références abstraites sans aucune marque. Pour n'importe quelle activité (coach sportive, cabinet, artisan, SaaS…). Use when the user asks for a landing page prompt, a design brief, an art direction, a random design style, « un prompt pour ma landing », « une direction artistique », « varie le style », or invokes /brief-direction-artistique, and inside /finaliser-mvp when the project has no visual direction yet.
argument-hint: [l'activité et sa cible] [--n 3 pour trois directions] [--en pour un prompt en anglais]
---

# Brief de direction artistique pour une landing page

Tu écris un prompt qu'une autre IA (ou `frontend-design` dans `/finaliser-mvp`) suivra pour concevoir **une seule
landing page cohérente, en un défilement continu**. Le prompt parle de sensation, d'atmosphère, de direction visuelle,
de progression émotionnelle et de références abstraites ; pas de code, pas de détail d'implémentation, aucun nom de
marque, d'application, de salle, de plateforme ou d'outil de design.

## 1. L'activité

Prends l'activité dans la demande (« une coach sportive », « un cabinet d'expertise comptable »). Dans un projet qui a
un PRD ou une note produit, pars de là. Si rien ne la donne, pose une seule question à choix (outil AskUserQuestion)
avant d'aller plus loin. Une charte existante (couleurs, typographies) s'impose au style tiré : dis-le dans le prompt.

## 2. Le tirage, vraiment au hasard

Ne choisis **jamais** un style par goût : pas de repli sur Neobrutalist, Minimal, Dark Mode ou un favori. Lance :

```
python .claude/skills/brief-direction-artistique/tirage.py style
```

(dans le dépôt du socle : `python skills/brief-direction-artistique/tirage.py style`). Le script tire au hasard
système parmi 45 styles, en écartant les cinq derniers tirés sur le poste. Avec `--n 3`, trois styles distincts pour
trois briefs. Sans Python, dis-le et tire avec une source de hasard réelle ; jamais « au hasard » de tête.

Un style manifestement déplacé pour l'activité (par exemple une esthétique de fête pour un service funéraire) se
retire **une fois**, en le disant ; le second tirage est gardé. « Un autre style plus adapté » n'est permis que dans ce
cas, et se justifie en une phrase.

Puis le **positionnement** : écris une liste numérotée de 8 à 12 positionnements crédibles pour cette activité (pour
une coach sportive : musculation, perte de poids, recomposition corporelle, débutantes, fitness féminin, entraînement à
domicile, performance athlétique, mobilité, habitudes saines, coaching premium…), puis
`python …/tirage.py rang <taille de la liste>` désigne le rang retenu.

Annonce le résultat en une ligne : « Style tiré : … · Positionnement tiré : n° … ».

## 3. Le prompt, en exactement trois paragraphes

Dans la langue de l'utilisateur (français par défaut ; anglais avec `--en`), dans un bloc à copier, sans titre ni
liste à l'intérieur : trois paragraphes, ni plus ni moins.

**Paragraphe 1.** Le style tiré et le positionnement retenu, nommés clairement. La demande : concevoir une seule
landing page cohérente pour cette activité. Les qualités émotionnelles que le visiteur doit ressentir en arrivant
(motivation, confiance, énergie, rigueur, réassurance, ambition, bien-être… celles qui conviennent à l'activité). Comment
la hiérarchie visuelle et le défilement construisent pas à pas la confiance et l'envie d'agir. Des touches de couleur
quand le style s'y prête, en restant professionnel et fidèle au style.

**Paragraphe 2.** La philosophie de design par l'émotion et l'expérience : ce que la typographie doit faire ressentir
(puissante, rassurante, premium, énergique, accessible, raffinée, orientée performance…) ; la sensation des
interactions et animations (précises et dynamiques, fluides, contrôlées, douces et organiques, franches et
énergisantes…) ; la progression émotionnelle du parcours, de la promesse à la méthode, aux bénéfices, à la crédibilité,
aux offres, aux preuves et transformations, à la réassurance, jusqu'à un appel à l'action final fort. Le tout comme
**un seul récit continu et intentionnel**.

**Paragraphe 3.** Des références abstraites qui saisissent l'esthétique, sans marque : lieux, mouvements culturels,
périodes artistiques, univers éditoriaux, architecture, photographie (de sport, de mode, documentaire…), paysages,
expériences de bien-être haut de gamme, lieux d'entraînement exigeants, ateliers d'artisans… selon l'activité. Comment
ces références doivent nourrir la qualité émotionnelle, le raffinement visuel, le mouvement, l'assurance et le soin
du résultat. Elles restent de haut niveau, pour laisser le plus de liberté d'interprétation.

## 4. Les garde-fous du contenu

Le prompt reste crédible, motivant, inclusif et professionnel. Il ne demande ni promesse chiffrée sans preuve, ni
résultat garanti, ni faux témoignage, ni comparaison avec un concurrent nommé : ce sont des pratiques commerciales
trompeuses (`/conformite-legale-site`, point 11). Pour une activité de santé, de sport ou de bien-être : aucune
promesse médicale, aucune image du corps qui stigmatise.

Deux générations doivent donner deux identités visuelles nettement différentes : relis le brief précédent de la
conversation s'il y en a un, et vérifie que style, palette évoquée et références ne se recoupent pas.

## 5. Après le brief

Propose en une ligne la suite : `/finaliser-mvp` avec ce brief comme direction visuelle (le skill `frontend-design`
en tire son plan de couleurs, typographies et mise en page), ou trois autres tirages (`--n 3`) pour comparer.

## Pour aller plus loin : lectures d'UX et de design

À lire pour nourrir un brief ou une relecture, **pas à installer** : un skill tiers n'entre dans un projet qu'après
la marche à suivre du socle (fiche 11, P11). Statuts relevés le 27/11/2026.

| Dépôt | Ce qu'on y trouve | Statut au socle |
|---|---|---|
| [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) — `frontend-design` | Direction visuelle propre au sujet, défauts visuels des pages générées à éviter | Activé dans chaque projet (fiche 11, P14) |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 51 styles, 194 palettes, 74 associations de polices, 141 règles UX | Règles écrites reprises dans `regles-ui-ux` (27/11/2026) |
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | Conversion, rédaction, référencement d'une page | `cro`, `copywriting`, `seo-audit`, `ai-seo` repris (27/11/2026) |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Vocabulaire de design pour agents : relecture, polissage, ergonomie, accessibilité, états vides | À évaluer (fiche 11 §4) : son lanceur télécharge un exécutable |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | Direction artistique, images de référence | Écarté (fiche 11 §5) : réseau et navigateur requis |
| [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | Chasse aux pages « générées par IA » | Écarté (fiche 11 §5) : peut appeler un autre fournisseur d'IA |
| [GoogleChrome/modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance) | Bonnes pratiques web à jour (plugin de la place de marché officielle) | Non évalué |
| [alexpate/awesome-design-systems](https://github.com/alexpate/awesome-design-systems) | Systèmes de design publics, pour s'inspirer d'une rigueur de composants | Lecture |
| [bradtraversy/design-resources-for-developers](https://github.com/bradtraversy/design-resources-for-developers) | Ressources de design : polices, palettes, icônes, illustrations (vérifier chaque licence) | Lecture |
| [w3c/wcag](https://github.com/w3c/wcag) | Les règles d'accessibilité WCAG elles-mêmes | Référence |
| [dequelabs/axe-core](https://github.com/dequelabs/axe-core) et [GoogleChrome/lighthouse](https://github.com/GoogleChrome/lighthouse) | Contrôle automatique d'accessibilité et de performance d'une page | Outils de vérification |
