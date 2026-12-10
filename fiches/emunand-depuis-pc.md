---
titre: "NxNandManager : gérer l'emuNAND de la Switch depuis un PC"
court: "Gérer l'emuNAND depuis un PC"
rubrique: "Installer et entretenir"
desc: "Utiliser NxNandManager sous Windows pour créer, cloner ou transférer l'emuNAND d'une Switch, par exemple vers une carte microSD plus grande."
seo: "NxNandManager : cloner l'emuNAND sur une carte plus grande"
ordre: 90
---

**NxNandManager** est un outil Windows qui manipule les sauvegardes de NAND et les emuNAND depuis l'ordinateur. C'est la méthode propre pour **changer de carte microSD** sans recréer l'emuNAND.

## Ce que permet NxNandManager
- Créer une emuNAND (en partition ou en fichiers) à partir d'une sauvegarde de NAND.
- Cloner une emuNAND d'une carte vers une autre, plus grande.
- Lire le contenu d'une sauvegarde, avec les clés de la console (`prod.keys`).

## Cloner l'emuNAND sur une carte microSD plus grande
1. Copiez tous les fichiers de l'ancienne carte sur l'ordinateur.
2. Avec NxNandManager, **sauvegardez l'emuNAND** de l'ancienne carte.
3. Préparez la nouvelle carte : partitionnez-la avec Hekate (voir [Préparer la carte microSD](preparer-carte-microsd.html)).
4. Avec NxNandManager, **restaurez l'emuNAND** sur la nouvelle carte.
5. Recopiez les fichiers, puis démarrez Atmosphère sur l'emuNAND.

> [!WARNING]
> Une emuNAND en partition ne se copie pas par glisser-déposer : la partition est invisible dans l'explorateur de fichiers.

## Lectures complémentaires
- [Changer de carte sans tout casser](/carte-sd.html)
- [Créer une emuMMC avec NxNandManager (Hackintendo)](https://hackintendo.com/tutoriaux/switch/emummc_nxnandmanager/)
