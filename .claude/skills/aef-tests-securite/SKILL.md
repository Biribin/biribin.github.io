---
name: aef-tests-securite
description: Pose ou complète dans un logiciel d'AEF Solutions la batterie des 20 attaques « niveau test d'intrusion » (HTTP/2 Rapid Reset, troncature d'identifiant, SAML, nOAuth, alias GraphQL, rejeu 2FA, ReDoS, confusion d'algorithme JWT, request smuggling, empoisonnement de cache, IP usurpée, vues qui contournent la RLS, Math.random, attaque temporelle, oracle de remplissage, pollution de prototype, injection par gabarit, XXE, détournement de WebSocket, Unicode) — chaque attaque rejouée sur le code qui l'expose, ou vérifiée absente, chaque test vu rouge avant d'être cru, chaque faille trouvée corrigée dans la même pull request (SEC-27, SEC-07). Use when the user says « tests de sécurité », « les 20 attaques », « test d'intrusion », « pentest », « est-ce qu'on peut nous pirater », « rajoute les tests de sécurité », before a production release, when a new attack surface appears (login, token, webhook, file upload, regex on outside input, link built from data, outgoing call built from data, new API route, new SAML/OAuth/JWT/GraphQL/XML/WebSocket dependency), at the quarterly review, or invokes /aef-tests-securite.
---

# Les 20 attaques, en tests

Référence : `.claude/aef-socle/knowledge/02-securite.md` §7 ter et l'exigence **SEC-27** de `09-exigences.csv`, avec
SEC-07 (un correctif de sécurité s'accompagne d'un test qui échoue sans lui). Cite l'identifiant de chaque règle.

Le livrable : `tests/securite-20-attaques.test.ts` dans le projet, qui tourne dans la chaîne d'intégration, et les
failles qu'il a trouvées corrigées dans la même pull request.

## Quand l'utiliser

| Moment | Ce qu'on fait |
|---|---|
| Nouveau projet, dès qu'il y a du code serveur | Poser la batterie avec le modèle, la plupart des blocs en « surface absente » |
| Avant chaque mise en production (`/aef-avant-production`, ligne SEC-27) | Relire chaque bloc contre le code du jour, combler les trous |
| Une **surface nouvelle** apparaît : connexion, jeton, webhook, envoi de fichier, expression régulière sur une entrée venue de dehors, lien affiché tiré d'une donnée, appel sortant construit avec une donnée, nouvelle route d'API, nouvelle dépendance SAML / OAuth / JWT / GraphQL / XML / WebSocket | Remplacer le test « surface absente » concerné par le vrai test, dans la même pull request |
| Un test « surface absente » casse | C'est voulu : quelqu'un a ajouté la brique. Écrire le vrai test avant de fusionner |
| Revue trimestrielle (SEC-01) | Relancer, relire le tableau ci-dessous, noter au registre de preuves |

**Ne pas l'utiliser** pour : une question sur une règle (`/aef-socle`) ; l'audit complet du projet
(`/aef-verifier-socle`, qui contrôle SEC-27 parmi les autres) ; un site statique sans code serveur, sans formulaire ni
script (SEC-27 y est « sans objet », à noter au registre des décisions, SEC-03).

## Déroulé

1. **Inventorier ce qui entre de dehors.** Formulaires et actions serveur, routes d'API, webhooks, courriels lus,
   réponses d'API tierces, fichiers reçus, en-têtes. Une entrée « interne » qui recopie une donnée externe (une vue
   qui lit des courriels, par exemple) est externe.
2. **Classer chaque attaque** du tableau ci-dessous en trois sortes :
   - *rejouée* : le projet a le code visé, on rejoue l'attaque contre lui ;
   - *surface absente* : le projet n'a pas la brique, le test vérifie qu'elle reste absente (dépendance et code) ;
   - *infrastructure* : on vérifie les réglages qui la tiennent hors de portée (version de Node, port publié,
     proxy, image épinglée).
3. **Copier le modèle** `modele-tests-securite.ts.txt` (dans ce dossier) en `tests/securite-20-attaques.test.ts`, et
   l'adapter : chemins, doublures, blocs propres au projet. Les `it.todo('À ADAPTER …')` sont ce que le modèle ne
   peut pas écrire à la place du projet : la batterie n'est complète que quand il n'en reste aucun.
   Si le projet n'a pas de lanceur de tests, poser `vitest` (exacte version épinglée) et `"test": "vitest run"`.
4. **Faire passer chaque test au rouge avant de le croire.** Un test jamais vu rouge ne prouve rien. Pour une
   attaque rejouée : le lancer sur le code d'avant la correction, ou casser exprès la protection une fois. Un test
   « surface absente » : vérifier qu'il casse si on ajoute la dépendance.
5. **Corriger ce qui casse**, dans la même pull request (SEC-07). Une faille trouvée en chemin hors du périmètre
   va dans le compte rendu en une ligne, pas dans la pull request.
6. **Brancher dans la chaîne d'intégration** (`pnpm test`) et inscrire la preuve au registre au nom de SEC-27 :
   chemin du fichier et nombre de tests verts.

Règles qui ne se discutent pas : aucune donnée personnelle réelle ni aucun secret dans les tests (SEC-25, fiche 13) ;
la base et le réseau sont remplacés par des doublures ; un test d'intégration contre une base ne tourne que si une
variable désigne une base **d'essai** (`*_ESSAI_URL`), jamais la production.

## Les 20 attaques dans un projet AEF (Next.js, PostgreSQL)

| # | Attaque | Ce qu'on teste |
|---|---|---|
| 1 | HTTP/2 Rapid Reset | *Infrastructure.* Node postérieur au correctif (20.8.1, 18.18.2), image épinglée par empreinte, port publié sur la boucle locale ou derrière le proxy seulement ; pas de serveur HTTP/2 maison |
| 2 | Identifiant de 52 caractères (bcrypt tronque à 72 octets) | Une entrée trop longue est **refusée, jamais tronquée** : mot de passe borné en octets avant hachage, longueur maximale sur chaque champ du schéma, identifiant validé entier (UUID + suffixe refusé) |
| 3 | Contournement SAML | Signature vérifiée sur l'assertion entière, assertion multiple refusée ; sinon surface absente |
| 4 | nOAuth (identité tirée du courriel) | L'identité vient de `sub` + émetteur, jamais d'une adresse non prouvée (SEC-17) ; sinon surface absente |
| 5 | Alias GraphQL (mille opérations en une requête) | Chaque traitement par lot est plafonné, quoi que poste le client ; limite de débit par opération ; sinon surface absente |
| 6 | Rejeu d'un code 2FA | Code et lien magique à usage unique, consommés en base ; formulaire rejoué ou identifiant répété dans un lot compté une fois ; clé d'idempotence (SEC-15) |
| 7 | ReDoS | Chaque expression régulière qui lit une entrée externe : 200 000 caractères piégés lus en moins de 200 ms. Correction la plus sûre : plafonner la longueur **avant** l'expression |
| 8 | Confusion d'algorithme JWT | Algorithme imposé à la vérification, jamais lu dans le jeton ; plus largement, ne rien croire de ce que la requête dit d'elle-même (rôle relu en base, SEC-06 ; objet relu chez le tiers avant d'agir) |
| 9 | Request smuggling | *Infrastructure* pour le proxy. Dans le code : un appel sortant construit avec une donnée externe refuse les segments `.` et `..`, encode les paramètres, refuse CR et LF |
| 10 | Empoisonnement de cache | `Cache-Control: no-store` sur les sondes et les réponses authentifiées ; une réponse en erreur n'est pas gardée en cache ; la clé de cache contient tout ce qui change la réponse (établissement compris) |
| 11 | En-tête d'IP usurpé | SEC-22 : aucune décision sur la première valeur de `X-Forwarded-For` ; test qui cherche ces en-têtes dans le code |
| 12 | Les vues contournent la RLS | Une vue s'exécute avec les droits de son propriétaire : `security_invoker = true` (PostgreSQL 15+), ou un rôle d'application qui ne lit **aucune** table, seulement les vues ; test d'isolation BDD-01 ; test d'intégration sur base d'essai qui compte les tables lisibles par le rôle |
| 13 | Jetons tirés de `Math.random` | `crypto.randomUUID()` ou `randomBytes` ; test : aucun `Math.random` dans `src/` hors affichage |
| 14 | Attaque temporelle | Secret comparé avec `timingSafeEqual` (SEC-23) ; test : aucun `===` entre un secret et une valeur reçue ; toute nouvelle route d'API relue |
| 15 | Oracle de remplissage | AES-GCM seulement, jamais CBC ; une erreur de déchiffrement ne se distingue pas d'une autre ; sinon surface absente |
| 16 | Pollution de prototype | Pas de fusion profonde d'un objet reçu ; `Map` ou `Object.create(null)` pour des clés venues de dehors ; schéma strict ; test avec `__proto__` et `constructor` |
| 17 | Injection par gabarit | SQL toujours paramétré, et **liste blanche** quand un nom est interpolé (fonction, colonne, ordre de tri) ; redirection interne seulement (SEC-19) ; lien rendu seulement en `http(s):` ; aucun `dangerouslySetInnerHTML` sur une donnée externe ; gabarits de courriel échappés |
| 18 | XXE | Pas de parseur XML, ou entités externes coupées. Attention : un DOCX ou un XLSX importé **est** du XML |
| 19 | Détournement de WebSocket | Origin vérifiée : `serverActions.allowedOrigins` en liste close, jamais `*` ni `null` (SEC-18) ; poignée de main WebSocket qui vérifie l'Origin ; sinon surface absente |
| 20 | Unicode (Spotify, 2013) | Identifiant (courriel, nom) normalisé NFKC **avant** le contrôle d'unicité et la comparaison, normalisation idempotente ; garde-fou écrit en ASCII : replier (NFKD, sans accents ni invisibles) puis refuser ce qui reste hors ASCII (« Dеploy » avec un е cyrillique) |

## Ce que la première batterie a trouvé (aef-pilotage, 04/12/2026)

Six failles réelles dans un logiciel interne de 3 000 lignes, toutes corrigées dans la même pull request :

- ReDoS : trois expressions quadratiques sur l'objet des courriels, 200 000 caractères bloquaient le serveur ~40 s ;
- un lien `javascript:` venu de la base pouvait être rendu ;
- un dépôt nommé `aef/..` faisait sortir l'appel GitHub de `/repos/` ;
- un nom de fonction SQL interpolé sans liste blanche dans la fonction elle-même ;
- un identifiant répété dans « tout valider » était traité plusieurs fois ;
- « Ｄｅｐｌｏｙ » et « Dеploy » (cyrillique) échappaient au garde-fou qui interdit de relancer un déploiement.

Et deux faux positifs à ne pas reproduire : une recherche de noms de tables qui attrapait « jarvis.ts » dans un
commentaire (chercher dans le SQL seulement : `FROM|JOIN|INTO|UPDATE ... schema.objet`) ; un caractère invisible
(U+200B) qui fusionne deux noms, ce qui est **voulu** puisque les deux s'affichent pareil.
