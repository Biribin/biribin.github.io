"""Aiguillage des demandes de site, lancé à chaque message envoyé à Claude Code (crochet UserPromptSubmit).

Quand le message demande de créer, reprendre, refaire ou finaliser un site ou une application web, il ajoute au
contexte la consigne du socle (fiche 05 §7) : dérouler /finaliser-mvp et enchaîner les skills d'UX et de design.
Une fois par session au plus, pour ne pas répéter la consigne à chaque message de la même discussion.
Lit le message sur l'entrée standard (JSON du crochet) ; ne bloque jamais : toute erreur le laisse silencieux.
"""
import json
import re
import sys
from pathlib import Path

TAMPON = Path.home() / ".claude" / "aef-aiguillage-site.txt"
GARDEES = 200  # sessions retenues dans le tampon

OBJET = (r"site(s)?( (web|internet|vitrine))?|landing( page)?|page d'accueil|page de vente|page publique|vitrine"
         r"|boutique en ligne|e-?commerce|application web|app web|webapp|web app|saas|mvp|maquette|front(-| )?end"
         r"|website|homepage")
ACTION = (r"cr[ée]|fai[st]|faire|fabriqu|constru|lanc|refai|refon|refaire|finalis|termin|d[ée]velopp|mont|code|coder"
          r"|design|nouveau|nouvelle|build|make|create|redesign|finish|ship")
DEMANDE = re.compile(rf"\b({ACTION})\w*\b.{{0,80}}\b({OBJET})\b|\b({OBJET})\b.{{0,40}}\b(à|a) (créer|faire|refaire|finaliser)",
                     re.I | re.S)

CONSIGNE = """Demande de site ou d'application web détectée (socle, fiche 05 §7). Annonce en une ligne les commandes
que tu vas enchaîner, puis :
1. `/finaliser-mvp` : documents et décisions du projet d'abord, diagnostic, plan MVP, plan technique.
2. Sans charte ni direction visuelle : `/brief-direction-artistique` (style et positionnement tirés au sort, brief en
   trois paragraphes). Puis le skill `frontend-design` (plugin officiel) avant d'écrire l'interface : plan de
   couleurs, typographies et mise en page, revu contre le brief avant de coder. Un site cité comme modèle (« comme
   Stripe ») : `design-md` fournit son DESIGN.md.
3. Pendant l'écriture : `copywriting` pour les textes, `cro` pour la landing et les formulaires, `regles-ui-ux` sur
   chaque écran, `modern-web-guidance` avant chaque composant ou effet en HTML, CSS ou JavaScript client,
   `seo-audit` (et `ai-seo` si le site veut être cité par les IA), puis `unslop` sur les écrans produits.
4. `/conformite-legale-site` pour toute page publique.
5. Skill `run` pour vérifier les parcours dans l'application lancée, puis `/visiteurs` sur l'adresse (aperçu ou en
   ligne) si cette commande existe sur le poste.
Un skill absent se signale en une ligne et ne bloque pas le reste."""


def est_demande_de_site(message):
    return bool(DEMANDE.search(message or ""))


def deja_vu(session):
    """Note la session ; vrai si l'aiguillage y a déjà parlé."""
    if not session:
        return False
    vues = TAMPON.read_text(encoding="utf-8").split() if TAMPON.exists() else []
    if session in vues:
        return True
    TAMPON.write_text("\n".join((vues + [session])[-GARDEES:]), encoding="utf-8")
    return False


def main():
    try:
        # Octets décodés en UTF-8 : sys.stdin suivrait la page de code du poste (cp1252 sous Windows).
        entree = json.loads(sys.stdin.buffer.read().decode("utf-8", "replace") or "{}")
        if est_demande_de_site(entree.get("prompt", "")) and not deja_vu(entree.get("session_id", "")):
            sys.stdout.reconfigure(encoding="utf-8")
            print(CONSIGNE)
    except Exception:  # un aiguillage en panne ne doit jamais gêner la session
        pass
    sys.exit(0)


if __name__ == "__main__":
    main()
