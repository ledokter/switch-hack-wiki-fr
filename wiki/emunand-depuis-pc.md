# NxNandManager : cloner l'emuNAND sur une carte plus grande

> Utiliser NxNandManager sous Windows pour créer, cloner ou transférer l'emuNAND d'une Switch, par exemple vers une carte microSD plus grande.

Source : https://switch.zap-info.com/wiki/emunand-depuis-pc.html · mise à jour : 2026-12-09

**NxNandManager** est un outil Windows qui manipule les sauvegardes de NAND et les emuNAND depuis l'ordinateur. C'est la méthode propre pour **changer de carte microSD** sans recréer l'emuNAND.

## Ce qu'il permet

- Créer une emuNAND (en partition ou en fichiers) à partir d'une sauvegarde de NAND.
- Cloner une emuNAND d'une carte vers une autre, plus grande.
- Lire le contenu d'une sauvegarde, avec les clés de la console (`prod.keys`).

## Passer à une carte plus grande

1. Copiez tous les fichiers de l'ancienne carte sur l'ordinateur.
2. Avec NxNandManager, **sauvegardez l'emuNAND** de l'ancienne carte.
3. Préparez la nouvelle carte : partitionnez-la avec Hekate (voir [Préparer la carte microSD](https://switch.zap-info.com/wiki/preparer-carte-microsd.html)).
4. Avec NxNandManager, **restaurez l'emuNAND** sur la nouvelle carte.
5. Recopiez les fichiers, puis démarrez Atmosphère sur l'emuNAND.

Une emuNAND en partition ne se copie pas par glisser-déposer : la partition est invisible dans l'explorateur de fichiers.

## Lectures complémentaires

- [Changer de carte sans tout casser](https://switch.zap-info.com/carte-sd.html)
- [Créer une emuMMC avec NxNandManager (Hackintendo)](https://hackintendo.com/tutoriaux/switch/emummc_nxnandmanager/)

#### Dans la rubrique « Installer et entretenir »

- [Préparer la carte microSD](https://switch.zap-info.com/wiki/preparer-carte-microsd.html)
- [Créer l'emuNAND](https://switch.zap-info.com/wiki/creer-emunand.html)
- [Sauvegarder la NAND et les clés](https://switch.zap-info.com/wiki/sauvegarder-nand-cles.html)
- [Mettre à jour](https://switch.zap-info.com/wiki/mettre-a-jour.html)
- [Désinstaller le CFW](https://switch.zap-info.com/wiki/desinstaller-cfw.html)

[Toutes les fiches du wiki](https://switch.zap-info.com/wiki/)
