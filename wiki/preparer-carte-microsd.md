# Formater la carte SD Switch : FAT32 ou exFAT ?

> Quel format choisir pour la carte microSD d'une Switch pucée, pourquoi préférer le FAT32 à l'exFAT, et comment formater sans perdre de données.

Source : https://switch.zap-info.com/wiki/preparer-carte-microsd.html · mise à jour : 2026-12-09

La Switch accepte deux formats de carte. Pour une console pucée, l'un est nettement plus sûr.

## FAT32 : le choix recommandé

- Il fonctionne sur toutes les versions du système, sans mise à jour particulière.
- Il résiste mieux aux coupures : avec les homebrews qui écrivent beaucoup (RetroArch par exemple), c'est un vrai avantage.
- Sa seule limite, 4 Go par fichier, ne gêne pas l'usage courant.

## exFAT : possible, mais plus fragile

- Le système de Nintendo a besoin d'une mise à jour spéciale pour le lire. Sans elle, la console réclame une mise à jour au démarrage.
- Son pilote est plus sujet à la **corruption de données**, surtout en cas d'extinction brutale ou de retrait de la carte.

## Comment formater

1. **Copiez tout le contenu de la carte** sur un ordinateur.
2. Le plus simple : laissez **Hekate partitionner la carte** (Tools, puis Partition SD). Il la formate lui-même en FAT32.
3. Depuis Windows, l'outil intégré refuse le FAT32 au-delà de 32 Go : utilisez un utilitaire comme *guiformat* .

Pendant le partitionnement, Hekate ne met de côté qu'environ 1 Go de fichiers. Tout le reste est effacé : sauvegardez avant.

Choisir la carte elle-même (capacité, vitesse, contrefaçons) : voir [le guide de la carte microSD](https://switch.zap-info.com/carte-sd.html).

#### Dans la rubrique « Installer et entretenir »

- [Créer l'emuNAND](https://switch.zap-info.com/wiki/creer-emunand.html)
- [Sauvegarder la NAND et les clés](https://switch.zap-info.com/wiki/sauvegarder-nand-cles.html)
- [Mettre à jour](https://switch.zap-info.com/wiki/mettre-a-jour.html)
- [Désinstaller le CFW](https://switch.zap-info.com/wiki/desinstaller-cfw.html)
- [Gérer l'emuNAND depuis un PC](https://switch.zap-info.com/wiki/emunand-depuis-pc.html)

[Toutes les fiches du wiki](https://switch.zap-info.com/wiki/)

Fiche adaptée en français de [wiki.hacks.guide](https://wiki.hacks.guide/wiki/Switch:ExFAT), sous licence [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr). Cette fiche est diffusée sous la même licence.
