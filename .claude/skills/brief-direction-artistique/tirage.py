"""Tirage au sort d'un style de design, ou d'un rang dans une liste, pour /brief-direction-artistique.

    python tirage.py style              # un style, différent des 5 derniers tirés sur ce poste
    python tirage.py style --n 3        # trois styles distincts
    python tirage.py rang 10            # un nombre entre 1 et 10 (pour choisir un positionnement)

Le hasard vient du système (module secrets), pas d'une préférence de l'assistant : c'est ce qui garantit des
directions vraiment différentes d'une génération à l'autre. L'historique ne garde que des noms de styles.
"""
import secrets
import sys
from pathlib import Path

HISTORIQUE = Path.home() / ".claude" / "aef-tirages-styles.txt"
EVITES = 5

STYLES = [
    "Neobrutalist", "Swiss/International", "Editorial", "Glassmorphism", "Retro-futuristic", "Bauhaus", "Art Deco",
    "Minimal", "Flat", "Material", "Neumorphic", "Monochromatic", "Scandinavian", "Japandi", "Dark Mode First",
    "Modernist", "Organic/Fluid", "Corporate Professional", "Tech Forward", "Luxury Minimal", "Neo-Geo", "Kinetic",
    "Gradient Modern", "Typography First", "Metropolitan", "Athletic Editorial", "Wellness Luxury", "Energetic Pop",
    "Performance Tech", "Natural Wellness", "Memphis", "Mid-Century Modern", "Constructivist", "Brutalist Web",
    "Y2K", "Risograph Print", "Collage/Mixed Media", "Hand-Drawn Organic", "Architectural Grid",
    "Warm Craft", "Cinematic", "Data-Driven Clarity", "Nordic Noir", "Mediterranean Sun", "Zine Culture",
]


def lire_historique():
    try:
        return [l for l in HISTORIQUE.read_text(encoding="utf-8").splitlines() if l in STYLES]
    except OSError:
        return []


def tirer_styles(n):
    recents = lire_historique()[-EVITES:]
    possibles = [s for s in STYLES if s not in recents] or list(STYLES)
    tires = []
    for _ in range(min(n, len(possibles))):
        choix = secrets.choice(possibles)
        possibles.remove(choix)
        tires.append(choix)
    try:
        HISTORIQUE.write_text("\n".join((lire_historique() + tires)[-50:]), encoding="utf-8")
    except OSError:
        pass  # sans historique, le tirage reste au hasard
    return tires


def main(args):
    sys.stdout.reconfigure(encoding="utf-8")
    if args[:1] == ["style"]:
        n = int(args[args.index("--n") + 1]) if "--n" in args else 1
        print("\n".join(tirer_styles(n)))
    elif args[:1] == ["rang"] and len(args) == 2 and args[1].isdigit() and int(args[1]) > 0:
        print(secrets.randbelow(int(args[1])) + 1)
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
