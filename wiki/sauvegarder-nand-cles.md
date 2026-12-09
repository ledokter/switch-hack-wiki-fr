# Sauvegarder la NAND Switch et ses clés (Lockpick_RCM)

> Comment sauvegarder la mémoire interne (NAND) d'une Switch avec Hekate et récupérer ses clés avec Lockpick_RCM, pour pouvoir la réparer un jour.

Source : https://switch.zap-info.com/wiki/sauvegarder-nand-cles.html · mise à jour : 2026-12-09

La sauvegarde de la NAND est **la seule copie de secours** de votre console. Elle contient des données uniques, impossibles à retrouver ailleurs. À faire une fois, avant toute expérience.

## 1. Sauvegarder la NAND avec Hekate

1. Dans Hekate : **Tools**, puis **Backup eMMC**.
2. Sauvegardez **eMMC BOOT0 & BOOT1**.
3. Puis **eMMC RAW GPP** : c'est la NAND complète. Comptez de 10 minutes à plus d'une heure selon la carte.
4. Éteignez, puis copiez le dossier `backup` de la carte sur un ordinateur. Il fait 29 Go (58 Go sur OLED) : vous pouvez le compresser.

## 2. Récupérer les clés avec Lockpick_RCM

Sans les clés de la console, une sauvegarde de NAND est illisible. 1. Copiez `Lockpick_RCM.bin` dans le dossier `bootloader/payloads` de la carte. 2. Dans Hekate, ouvrez **Payloads** et lancez-le. 3. Il crée `prod.keys` dans le dossier `switch` de la carte : gardez-le avec la sauvegarde.

Ces fichiers sont propres à votre console : ne les partagez jamais.

## Lectures complémentaires

- [Le guide complet de Hekate](https://switch.zap-info.com/hekate-switch.html#nand)
- [Réaliser un backup de sa sysMMC (Hackintendo)](https://hackintendo.com/tutoriaux/switch/backup_nand/)

#### Dans la rubrique « Installer et entretenir »

- [Préparer la carte microSD](https://switch.zap-info.com/wiki/preparer-carte-microsd.html)
- [Créer l'emuNAND](https://switch.zap-info.com/wiki/creer-emunand.html)
- [Mettre à jour](https://switch.zap-info.com/wiki/mettre-a-jour.html)
- [Désinstaller le CFW](https://switch.zap-info.com/wiki/desinstaller-cfw.html)
- [Gérer l'emuNAND depuis un PC](https://switch.zap-info.com/wiki/emunand-depuis-pc.html)

[Toutes les fiches du wiki](https://switch.zap-info.com/wiki/)
