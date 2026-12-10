---
titre: "Débricker une Switch sans sauvegarde de NAND"
court: "Débricker sans sauvegarde"
rubrique: "Dépannage"
desc: "Les possibilités de réparation d'une Switch qui ne démarre plus et n'a pas de sauvegarde de NAND : principes, outils et limites."
seo: "Débricker une Switch sans sauvegarde de NAND"
ordre: 210
---

Une console « brickée » ne démarre plus le système. Sans sauvegarde de NAND, la réparation reste souvent possible, mais elle est délicate.

## Le principe du débrickage sans sauvegarde
On reconstruit les parties système de la mémoire interne à partir de **fichiers système officiels** et des **clés de la console**. Les données propres à la console (numéro de série, certificats) doivent être intactes : si elles sont perdues, la console ne pourra plus aller en ligne.

## Ce qu'il faut pour débricker
- Pouvoir lancer Hekate : une puce, ou une V1 non patchée.
- Les clés de la console, récupérées avec Lockpick_RCM.
- Les fichiers système d'une version égale ou supérieure à celle qui était installée.
- Des outils spécialisés de reconstruction de NAND, utilisés sur ordinateur.

> [!WARNING]
> Une erreur à cette étape peut rendre la panne définitive. Si vous n'êtes pas à l'aise, confiez la console à un professionnel.

## Prévenir le brick : sauvegarder la NAND
[Sauvegardez la NAND et les clés](sauvegarder-nand-cles.html) dès l'installation : la restauration prend alors quelques minutes.

## Lecture complémentaire
- [Débricker une Switch sans dump de NAND (Hackintendo)](https://hackintendo.com/tutoriaux/switch/unbrick/)
