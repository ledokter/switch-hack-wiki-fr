# Wiki du hack Switch en français

Fiches pratiques en français sur la Nintendo Switch pucée : **Hekate**, **Atmosphère**, **emuNAND**, mises à jour, anti-bannissement, sauvegardes et dépannage (erreur fss0, mode RCM, carte microSD, écran noir après une puce).

Version web, avec glossaire et vérificateur de numéro de série : **https://switch.zap-info.com/wiki/**

Aucun contenu sur l'obtention de jeux piratés : ces fiches couvrent les homebrews, les sauvegardes de vos propres jeux, la réparation et la maintenance.

## Les fiches

- [Carte SD corrompue sur Switch : tester et récupérer](wiki/carte-sd-corrompue.md) : Les signes d'une carte microSD corrompue sur Switch, comment vérifier si elle est contrefaite ou défaillante, et comment récupérer.
- [Cheats Switch avec EdiZon-SE : installation et risques](wiki/cheats.md) : Utiliser les cheats sur une Switch pucée avec le moteur d'Atmosphère et EdiZon-SE, et les précautions pour ne pas se faire bannir.
- [Créer une emuNAND (emuMMC) avec Hekate : tuto Switch](wiki/creer-emunand.md) : Les étapes pour créer l'emuNAND (emuMMC) d'une Switch pucée avec Hekate : partitionnement, création, premier démarrage et erreurs courantes.
- [Débricker une Switch sans sauvegarde de NAND](wiki/debricker-sans-sauvegarde.md) : Les possibilités de réparation d'une Switch qui ne démarre plus et n'a pas de sauvegarde de NAND : principes, outils et limites.
- [Désinstaller Atmosphère et le CFW de sa Switch](wiki/desinstaller-cfw.md) : Comment revenir à une Switch d'origine : avec ou sans sauvegarde de NAND, et ce qu'il faut nettoyer sur la carte microSD.
- [Écran noir après la puce Picofly : quoi vérifier](wiki/ecran-noir-apres-puce.md) : Que faire quand une Switch reste sur un écran noir après la pose d'une puce PICOFLY : vérifications logicielles et renvoi vers le dépannage détaillé.
- [NxNandManager : cloner l'emuNAND sur une carte plus grande](wiki/emunand-depuis-pc.md) : Utiliser NxNandManager sous Windows pour créer, cloner ou transférer l'emuNAND d'une Switch, par exemple vers une carte microSD plus grande.
- [Erreur fss0 Hekate : cause et solution](wiki/erreur-fss0.md) : Que signifie l'erreur fss0 de Hekate sur Switch, pourquoi elle apparaît après un partitionnement ou une mise à jour, et comment la corriger.
- [Éviter le ban Switch : DNS-MITM et Exosphère (fin de 90DNS)](wiki/eviter-bannissement.md) : Comment réduire le risque de bannissement d'une Switch pucée : blocage DNS-MITM, masquage du numéro de série par Exosphère et règles d'usage.
- [Hekate, Atmosphère, Exosphère : qui fait quoi sur Switch](wiki/hekate-atmosphere-exosphere.md) : Le rôle de chaque brique logicielle d'une Switch pucée : Hekate (menu de démarrage), Atmosphère (système modifié) et Exosphère (sécurité).
- [Homebrew App Store Switch : les homebrews à installer](wiki/homebrew-app-store.md) : Le Homebrew App Store pour installer des homebrews sur Switch, et une sélection d'applications utiles après l'installation d'Atmosphère.
- [Jig RCM et RCM Loader : passer la Switch en mode RCM](wiki/jigs-injecteurs-rcm.md) : Les accessoires pour mettre une Switch V1 en mode RCM et lancer Hekate : jig, injecteur autonome, Joy-Con modifié. Avantages et risques de chaque solution.
- [Switch qui ne lit plus les cartouches après un hack](wiki/lecteur-cartouches.md) : Pourquoi le lecteur de cartouches d'une Switch pucée cesse de fonctionner après certaines mises à jour, et comment le réparer sans intervention matérielle.
- [Mettre à jour une Switch hackée : Atmosphère et Daybreak](wiki/mettre-a-jour.md) : Dans quel ordre mettre à jour Atmosphère, Hekate et le système de la Switch (Daybreak), et pourquoi ne jamais se précipiter sur une nouvelle version de Nintendo.
- [Zadig : installer le pilote RCM de la Switch (APX)](wiki/pilote-rcm-zadig.md) : Réparer le pilote USB quand Windows ne détecte pas une Switch en mode RCM : installation du bon pilote avec Zadig.
- [Formater la carte SD Switch : FAT32 ou exFAT ?](wiki/preparer-carte-microsd.md) : Quel format choisir pour la carte microSD d'une Switch pucée, pourquoi préférer le FAT32 à l'exFAT, et comment formater sans perdre de données.
- [Sauvegarder la NAND Switch et ses clés (Lockpick_RCM)](wiki/sauvegarder-nand-cles.md) : Comment sauvegarder la mémoire interne (NAND) d'une Switch avec Hekate et récupérer ses clés avec Lockpick_RCM, pour pouvoir la réparer un jour.
- [JKSV : sauvegarder et restaurer ses parties Switch](wiki/sauvegardes-de-jeux.md) : Sauvegarder et restaurer les parties de vos jeux Switch avec JKSV sur l'emuNAND, y compris pour les jeux sans sauvegarde en ligne.
- [emuNAND et sysNAND sur Switch : à quoi sert chacune](wiki/sysnand-emunand.md) : La différence entre la sysNAND (système d'origine) et l'emuNAND (copie sur la carte microSD), et à quoi sert chacune sur une Switch pucée.
- [TegraRCMGUI : « smashed the stack » et injection bloquée](wiki/tegrarcmgui-smashed-stack.md) : Comprendre les messages de TegraRCMGUI lors de l'injection d'un payload sur Switch : « smashed the stack with 0x0000 bytes », injecteur figé, console non détectée.
- [Thèmes Switch : installer avec NXThemes et Themezer](wiki/themes.md) : Installer des thèmes personnalisés sur une Switch pucée avec Themezer-NX ou NXThemesInstaller, et réparer une console qui plante après un thème.
- [Transférer des fichiers sur Switch : USB Hekate et FTP](wiki/transferer-fichiers.md) : Deux façons de copier des fichiers vers une Switch pucée sans retirer la carte microSD : par câble USB avec Hekate, ou sans fil par FTP.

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

- **Fiches du wiki** (`wiki/`) : [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr). Plusieurs fiches sont adaptées en français de [wiki.hacks.guide](https://wiki.hacks.guide/), sous la même licence ; la source est indiquée en bas de chaque fiche concernée.
- **Schémas** (`schemas/`) : [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr). Réutilisation libre, y compris commerciale, avec un lien vers https://switch.zap-info.com/depannage-picofly.html.

## Contribuer

Une erreur, une fiche périmée après une mise à jour d'Atmosphère ou de Hekate ? Ouvrez une *issue* ou une *pull request*.
