---
titre: "Créer une emuNAND (emuMMC) avec Hekate"
court: "Créer l'emuNAND"
rubrique: "Installer et entretenir"
desc: "Les étapes pour créer l'emuNAND (emuMMC) d'une Switch pucée avec Hekate : partitionnement, création, premier démarrage et erreurs courantes."
seo: "Créer une emuNAND (emuMMC) avec Hekate : tuto Switch"
ordre: 50
---

L'emuNAND se crée directement sur la console, avec Hekate. Comptez 15 à 30 minutes.

## Avant de créer l'emuNAND
- Une carte microSD de qualité, **sauvegardée** sur un ordinateur.
- Les fichiers d'Atmosphère et de Hekate copiés à la racine de la carte.
- La console chargée à plus de 50 %.

## Les étapes de création de l'emuNAND dans Hekate
1. **Tools, puis Partition SD.** Réservez la place de l'emuNAND : 29 Go pour une V1, une V2 ou une Lite, 58 Go pour une OLED. Lancez : le reste de la carte est formaté en FAT32.
2. **emuMMC, puis Create emuMMC.**
3. Choisissez **SD Partition**, puis **Part 1**, et laissez la copie se terminer.
4. Revenez à l'accueil et démarrez **Atmosphère sur l'emuNAND** depuis Launch.

## emuNAND en partition ou en fichiers ?
| | Partition | Fichiers |
|---|---|---|
| Vitesse | Un peu plus rapide | Un peu plus lente |
| Fiabilité | Moins sujette à la corruption | Plus sensible |
| Changer de carte | Clonage nécessaire | Simple copie |

Nous recommandons la **partition**.

> [!NOTE]
> Erreur « fss0 » au premier démarrage : voir [Erreur fss0](erreur-fss0.html). Changer de carte plus tard : voir [Gérer l'emuNAND depuis un PC](emunand-depuis-pc.html).
