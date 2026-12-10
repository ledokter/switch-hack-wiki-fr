---
titre: "emuNAND et sysNAND sur Switch : pourquoi deux systèmes"
court: "sysNAND et emuNAND"
rubrique: "Comprendre"
desc: "La différence entre la sysNAND (système d'origine) et l'emuNAND (copie sur la carte microSD), et à quoi sert chacune sur une Switch pucée."
seo: "emuNAND et sysNAND sur Switch : à quoi sert chacune"
ordre: 10
---

Une Switch pucée peut démarrer **deux systèmes séparés**. Toute la sécurité du hack repose sur cette séparation.

## La sysNAND : le système d'origine de la Switch
C'est la mémoire interne de la console, avec le système installé par Nintendo. On la garde **propre** : aucun homebrew, aucun logiciel non officiel. Elle sert à jouer à vos jeux et en ligne, comme sur une console normale.

## L'emuNAND : une copie du système sur la carte microSD
C'est une copie de la mémoire interne, stockée sur la carte microSD (on dit aussi *emuMMC*). Atmosphère démarre dessus. C'est là que vivent les homebrews, l'émulation et les réglages avancés. Elle reste **hors ligne** : aucune connexion aux serveurs Nintendo.

## Pourquoi séparer sysNAND et emuNAND
- Une erreur sur l'emuNAND ne touche pas la mémoire interne : on peut la recréer.
- Nintendo ne voit jamais l'activité de l'emuNAND, ce qui limite fortement le risque de bannissement.
- Les deux systèmes ont leurs propres sauvegardes de jeux et leurs propres mises à jour.

> [!NOTE]
> Au démarrage, Hekate vous laisse choisir entre les deux. Voir [Hekate, Atmosphère, Exosphère : qui fait quoi](hekate-atmosphere-exosphere.html).
