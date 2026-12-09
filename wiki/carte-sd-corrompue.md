# Carte SD corrompue sur Switch : tester et récupérer

> Les signes d'une carte microSD corrompue sur Switch, comment vérifier si elle est contrefaite ou défaillante, et comment récupérer.

Source : https://switch.zap-info.com/wiki/carte-sd-corrompue.html · mise à jour : 2026-12-09

Une carte corrompue donne des symptômes trompeurs : homebrews qui plantent, erreurs au démarrage, jeux qui ne se lancent plus.

## Les signes

- La console demande de formater la carte.
- Des fichiers disparaissent ou deviennent illisibles.
- Erreurs aléatoires au démarrage d'Atmosphère, comme [fss0](https://switch.zap-info.com/wiki/erreur-fss0.html).

## Vérifier la carte

1. Copiez tout ce qui est lisible sur un ordinateur.
2. Testez la carte avec **H2testw** (Windows) ou **F3** (macOS, Linux). Ils écrivent puis relisent toute la capacité : une carte contrefaite échoue au-delà de sa vraie taille.
3. Sur Mac, les fichiers copiés peuvent perdre leurs attributs : dans Hekate, l'outil de **réparation de l'attribut d'archive** corrige ce problème.

## Récupérer

- Carte saine : reformatez-la (voir [Préparer la carte microSD](https://switch.zap-info.com/wiki/preparer-carte-microsd.html)), puis recopiez vos fichiers.
- Carte défaillante ou contrefaite : remplacez-la.

Éteignez toujours complètement la console avant de retirer la carte : c'est la première cause de corruption après les contrefaçons.

#### Dans la rubrique « Dépannage »

- [Erreur fss0](https://switch.zap-info.com/wiki/erreur-fss0.html)
- [Lecteur de cartouches en panne](https://switch.zap-info.com/wiki/lecteur-cartouches.html)
- [Pilote RCM (Zadig)](https://switch.zap-info.com/wiki/pilote-rcm-zadig.html)
- [Message « smashed the stack »](https://switch.zap-info.com/wiki/tegrarcmgui-smashed-stack.html)
- [Écran noir après la puce](https://switch.zap-info.com/wiki/ecran-noir-apres-puce.html)
- [Débricker sans sauvegarde](https://switch.zap-info.com/wiki/debricker-sans-sauvegarde.html)

[Toutes les fiches du wiki](https://switch.zap-info.com/wiki/)
