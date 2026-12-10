---
titre: "Sauvegarder la NAND de la Switch et ses clés"
court: "Sauvegarder la NAND et les clés"
rubrique: "Installer et entretenir"
desc: "Comment sauvegarder la mémoire interne (NAND) d'une Switch avec Hekate et récupérer ses clés avec Lockpick_RCM, pour pouvoir la réparer un jour."
seo: "Sauvegarder la NAND Switch et ses clés (Lockpick_RCM)"
ordre: 60
---

La sauvegarde de la NAND est **la seule copie de secours** de votre console. Elle contient des données uniques, impossibles à retrouver ailleurs. À faire une fois, avant toute expérience.

## 1. Sauvegarder la NAND avec Hekate
1. Dans Hekate : **Tools**, puis **Backup eMMC**.
2. Sauvegardez **eMMC BOOT0 & BOOT1**.
3. Puis **eMMC RAW GPP** : c'est la NAND complète. Comptez de 10 minutes à plus d'une heure selon la carte.
4. Éteignez, puis copiez le dossier `backup` de la carte sur un ordinateur. Il fait 29 Go (58 Go sur OLED) : vous pouvez le compresser.

## 2. Récupérer les clés avec Lockpick_RCM
Sans les clés de la console, une sauvegarde de NAND est illisible.
1. Copiez `Lockpick_RCM.bin` dans le dossier `bootloader/payloads` de la carte.
2. Dans Hekate, ouvrez **Payloads** et lancez-le.
3. Il crée `prod.keys` dans le dossier `switch` de la carte : gardez-le avec la sauvegarde.

> [!WARNING]
> Ces fichiers sont propres à votre console : ne les partagez jamais.

## Lectures complémentaires
- [Le guide complet de Hekate](/hekate-switch.html#nand)
- [Réaliser un backup de sa sysMMC (Hackintendo)](https://hackintendo.com/tutoriaux/switch/backup_nand/)
