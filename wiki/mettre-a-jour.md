# Mettre à jour une Switch hackée : Atmosphère et Daybreak

> Dans quel ordre mettre à jour Atmosphère, Hekate et le système de la Switch (Daybreak), et pourquoi ne jamais se précipiter sur une nouvelle version de Nintendo.

Source : https://switch.zap-info.com/wiki/mettre-a-jour.html · mise à jour : 2026-12-09

La règle d'or : **Atmosphère et Hekate d'abord, système ensuite**. Chaque version d'Atmosphère ne prend en charge que les versions du système sorties avant elle.

## 1. Attendre la compatibilité

Quand Nintendo publie une mise à jour, n'installez rien tant qu'Atmosphère ne l'a pas prise en charge. Revenir à une version antérieure du système n'est **pas possible sans perdre de données**.

## 2. Mettre à jour Atmosphère et Hekate

1. Sauvegardez la carte microSD sur un ordinateur.
2. Téléchargez les dernières versions sur leurs pages officielles : [Atmosphère](https://github.com/Atmosphere-NX/Atmosphere/releases) et [Hekate](https://github.com/CTCaer/hekate/releases).
3. Copiez-les à la racine de la carte en remplaçant les anciens fichiers.
4. Sur une console pucée, remplacez aussi `payload.bin` à la racine par le nouveau fichier Hekate renommé.

## 3. Mettre à jour le système de l'emuNAND

- Utilisez **Daybreak**, fourni avec Atmosphère, depuis le menu des homebrews.
- Il installe des fichiers système extraits de **votre propre console**, par exemple depuis la sysNAND mise à jour normalement.
- Gardez les réglages, et choisissez l'installation exFAT seulement si votre carte est en exFAT.

Ne mettez jamais à jour l'emuNAND par la mise à jour en ligne de Nintendo.

## Lectures complémentaires

- [Mettre à jour sa Switch avec Daybreak (Hackintendo)](https://hackintendo.com/tutoriaux/switch/daybreak/)

#### Dans la rubrique « Installer et entretenir »

- [Préparer la carte microSD](https://switch.zap-info.com/wiki/preparer-carte-microsd.html)
- [Créer l'emuNAND](https://switch.zap-info.com/wiki/creer-emunand.html)
- [Sauvegarder la NAND et les clés](https://switch.zap-info.com/wiki/sauvegarder-nand-cles.html)
- [Désinstaller le CFW](https://switch.zap-info.com/wiki/desinstaller-cfw.html)
- [Gérer l'emuNAND depuis un PC](https://switch.zap-info.com/wiki/emunand-depuis-pc.html)

[Toutes les fiches du wiki](https://switch.zap-info.com/wiki/)
