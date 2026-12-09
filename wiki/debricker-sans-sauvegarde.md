# Débricker une Switch sans sauvegarde de NAND

> Les possibilités de réparation d'une Switch qui ne démarre plus et n'a pas de sauvegarde de NAND : principes, outils et limites.

Source : https://switch.zap-info.com/wiki/debricker-sans-sauvegarde.html · mise à jour : 2026-12-09

Une console « brickée » ne démarre plus le système. Sans sauvegarde de NAND, la réparation reste souvent possible, mais elle est délicate.

## Le principe

On reconstruit les parties système de la mémoire interne à partir de **fichiers système officiels** et des **clés de la console**. Les données propres à la console (numéro de série, certificats) doivent être intactes : si elles sont perdues, la console ne pourra plus aller en ligne.

## Ce qu'il faut

- Pouvoir lancer Hekate : une puce, ou une V1 non patchée.
- Les clés de la console, récupérées avec Lockpick_RCM.
- Les fichiers système d'une version égale ou supérieure à celle qui était installée.
- Des outils spécialisés de reconstruction de NAND, utilisés sur ordinateur.

Une erreur à cette étape peut rendre la panne définitive. Si vous n'êtes pas à l'aise, confiez la console à un professionnel.

## Mieux vaut prévenir

[Sauvegardez la NAND et les clés](https://switch.zap-info.com/wiki/sauvegarder-nand-cles.html) dès l'installation : la restauration prend alors quelques minutes.

## Lecture complémentaire

- [Débricker une Switch sans dump de NAND (Hackintendo)](https://hackintendo.com/tutoriaux/switch/unbrick/)

#### Dans la rubrique « Dépannage »

- [Erreur fss0](https://switch.zap-info.com/wiki/erreur-fss0.html)
- [Lecteur de cartouches en panne](https://switch.zap-info.com/wiki/lecteur-cartouches.html)
- [Pilote RCM (Zadig)](https://switch.zap-info.com/wiki/pilote-rcm-zadig.html)
- [Message « smashed the stack »](https://switch.zap-info.com/wiki/tegrarcmgui-smashed-stack.html)
- [Carte microSD corrompue](https://switch.zap-info.com/wiki/carte-sd-corrompue.html)
- [Écran noir après la puce](https://switch.zap-info.com/wiki/ecran-noir-apres-puce.html)

[Toutes les fiches du wiki](https://switch.zap-info.com/wiki/)
