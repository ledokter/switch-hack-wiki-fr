# Wiki du hack Switch en français

Fiches pratiques en français sur la Nintendo Switch pucée : **Hekate**, **Atmosphère**, **emuNAND**, mises à jour, anti-bannissement, sauvegardes et dépannage (erreur fss0, mode RCM, carte microSD, écran noir après une puce).

Version web, avec glossaire et vérificateur de numéro de série : **https://switch.zap-info.com/wiki/**

Aucun contenu sur l'obtention de jeux piratés : ces fiches couvrent les homebrews, les sauvegardes de vos propres jeux, la réparation et la maintenance.

## Les fiches

Les fiches sont dans le dossier [`fiches/`](fiches/), une par fichier, classées en cinq rubriques : Comprendre, Installer et entretenir, Utiliser, Dépannage, Matériel. Elles sont publiées automatiquement sur **https://switch.zap-info.com/wiki/** dès qu'une modification est acceptée.

## Un wiki communautaire

Corrections, mises à jour après une nouvelle version d'Atmosphère ou de Hekate, nouvelles fiches : toutes les contributions sont les bienvenues et relues avant publication. Lisez [CONTRIBUTING.md](CONTRIBUTING.md), [signalez simplement une erreur](../../issues/new?template=erreur.yml), ou passez par le [formulaire du site](https://switch.zap-info.com/contribuer.html), sans compte GitHub.

## Schémas techniques

Schémas de principe de la puce PICOFLY RP2040, en SVG et en PNG, réutilisables librement (voir la licence ci-dessous) :

| Schéma | Fichiers |
|---|---|
| Connexions du Picofly (eMMC, MOSFET, PMIC) | [SVG](schemas/schema-connexions.svg) · [PNG](schemas/schema-connexions.png) |
| Lire le code LED du Picofly | [SVG](schemas/schema-led.svg) · [PNG](schemas/schema-led.png) |
| Zones à inspecter sur la carte mère | [SVG](schemas/schema-cm.svg) · [PNG](schemas/schema-cm.png) |
| Analyseur logique RP2040 sur l'eMMC | [SVG](schemas/schema-analyseur.svg) · [PNG](schemas/schema-analyseur.png) |

Ils sont expliqués sur la page [Switch qui ne démarre plus après un Picofly](https://switch.zap-info.com/depannage-picofly.html).

## Aller plus loin

- [Hack Switch : le guide complet](https://switch.zap-info.com/hack-switch.html)
- [Atmosphère](https://switch.zap-info.com/atmosphere-switch.html) · [Hekate](https://switch.zap-info.com/hekate-switch.html)
- [Quel modèle de Switch : V1, V2, Lite, OLED](https://switch.zap-info.com/hack-switch.html#modele)
- Version lisible par les IA : [llms.txt](https://switch.zap-info.com/llms.txt)

## Licences

- **Fiches du wiki** (`fiches/`) : [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr). Plusieurs fiches sont adaptées en français de [wiki.hacks.guide](https://wiki.hacks.guide/), sous la même licence ; la source est indiquée en bas de chaque fiche concernée.
- **Schémas** (`schemas/`) : [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr). Réutilisation libre, y compris commerciale, avec un lien vers https://switch.zap-info.com/depannage-picofly.html.

## Contribuer

Voir [CONTRIBUTING.md](CONTRIBUTING.md).
