---
titre: "Carte microSD corrompue ou illisible sur Switch"
court: "Carte microSD corrompue"
rubrique: "Dépannage"
desc: "Les signes d'une carte microSD corrompue sur Switch, comment vérifier si elle est contrefaite ou défaillante, et comment récupérer."
seo: "Carte SD corrompue sur Switch : tester et récupérer"
ordre: 190
---

Une carte corrompue donne des symptômes trompeurs : homebrews qui plantent, erreurs au démarrage, jeux qui ne se lancent plus.

## Les signes d'une carte microSD corrompue
- La console demande de formater la carte.
- Des fichiers disparaissent ou deviennent illisibles.
- Erreurs aléatoires au démarrage d'Atmosphère, comme [fss0](erreur-fss0.html).

## Tester la carte avec H2testw ou F3
1. Copiez tout ce qui est lisible sur un ordinateur.
2. Testez la carte avec **H2testw** (Windows) ou **F3** (macOS, Linux). Ils écrivent puis relisent toute la capacité : une carte contrefaite échoue au-delà de sa vraie taille.
3. Sur Mac, les fichiers copiés peuvent perdre leurs attributs : dans Hekate, l'outil de **réparation de l'attribut d'archive** corrige ce problème.

## Récupérer ses fichiers et remplacer la carte
- Carte saine : reformatez-la (voir [Préparer la carte microSD](preparer-carte-microsd.html)), puis recopiez vos fichiers.
- Carte défaillante ou contrefaite : remplacez-la.

> [!WARNING]
> Éteignez toujours complètement la console avant de retirer la carte : c'est la première cause de corruption après les contrefaçons.
