# Créer une emuNAND (emuMMC) avec Hekate : tuto Switch

> Les étapes pour créer l'emuNAND (emuMMC) d'une Switch pucée avec Hekate : partitionnement, création, premier démarrage et erreurs courantes.

Source : https://switch.zap-info.com/wiki/creer-emunand.html · mise à jour : 2026-12-09

L'emuNAND se crée directement sur la console, avec Hekate. Comptez 15 à 30 minutes.

## Avant de commencer

- Une carte microSD de qualité, **sauvegardée** sur un ordinateur.
- Les fichiers d'Atmosphère et de Hekate copiés à la racine de la carte.
- La console chargée à plus de 50 %.

## Les étapes

1. **Tools, puis Partition SD.** Réservez la place de l'emuNAND : 29 Go pour une V1, une V2 ou une Lite, 58 Go pour une OLED. Lancez : le reste de la carte est formaté en FAT32.
2. **emuMMC, puis Create emuMMC.**
3. Choisissez **SD Partition**, puis **Part 1**, et laissez la copie se terminer.
4. Revenez à l'accueil et démarrez **Atmosphère sur l'emuNAND** depuis Launch.

## Partition ou fichiers ?

|  | Partition | Fichiers |
|---|---|---|
| Vitesse | Un peu plus rapide | Un peu plus lente |
| Fiabilité | Moins sujette à la corruption | Plus sensible |
| Changer de carte | Clonage nécessaire | Simple copie |

Nous recommandons la **partition**.

Erreur « fss0 » au premier démarrage : voir [Erreur fss0](https://switch.zap-info.com/wiki/erreur-fss0.html). Changer de carte plus tard : voir [Gérer l'emuNAND depuis un PC](https://switch.zap-info.com/wiki/emunand-depuis-pc.html).

#### Dans la rubrique « Installer et entretenir »

- [Préparer la carte microSD](https://switch.zap-info.com/wiki/preparer-carte-microsd.html)
- [Sauvegarder la NAND et les clés](https://switch.zap-info.com/wiki/sauvegarder-nand-cles.html)
- [Mettre à jour](https://switch.zap-info.com/wiki/mettre-a-jour.html)
- [Désinstaller le CFW](https://switch.zap-info.com/wiki/desinstaller-cfw.html)
- [Gérer l'emuNAND depuis un PC](https://switch.zap-info.com/wiki/emunand-depuis-pc.html)

[Toutes les fiches du wiki](https://switch.zap-info.com/wiki/)
