# emuNAND et sysNAND sur Switch : à quoi sert chacune

> La différence entre la sysNAND (système d'origine) et l'emuNAND (copie sur la carte microSD), et à quoi sert chacune sur une Switch pucée.

Source : https://switch.zap-info.com/wiki/sysnand-emunand.html · mise à jour : 2026-12-09

Une Switch pucée peut démarrer **deux systèmes séparés**. Toute la sécurité du hack repose sur cette séparation.

## La sysNAND : le système d'origine

C'est la mémoire interne de la console, avec le système installé par Nintendo. On la garde **propre** : aucun homebrew, aucun logiciel non officiel. Elle sert à jouer à vos jeux et en ligne, comme sur une console normale.

## L'emuNAND : la copie sur la carte microSD

C'est une copie de la mémoire interne, stockée sur la carte microSD (on dit aussi *emuMMC* ). Atmosphère démarre dessus. C'est là que vivent les homebrews, l'émulation et les réglages avancés. Elle reste **hors ligne** : aucune connexion aux serveurs Nintendo.

## Pourquoi c'est important

- Une erreur sur l'emuNAND ne touche pas la mémoire interne : on peut la recréer.
- Nintendo ne voit jamais l'activité de l'emuNAND, ce qui limite fortement le risque de bannissement.
- Les deux systèmes ont leurs propres sauvegardes de jeux et leurs propres mises à jour.

Au démarrage, Hekate vous laisse choisir entre les deux. Voir [Hekate, Atmosphère, Exosphère : qui fait quoi](https://switch.zap-info.com/wiki/hekate-atmosphere-exosphere.html).

#### Dans la rubrique « Comprendre »

- [Hekate, Atmosphère, Exosphère](https://switch.zap-info.com/wiki/hekate-atmosphere-exosphere.html)
- [Éviter le bannissement](https://switch.zap-info.com/wiki/eviter-bannissement.html)

[Toutes les fiches du wiki](https://switch.zap-info.com/wiki/)
