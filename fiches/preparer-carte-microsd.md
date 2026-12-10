---
titre: "Formater la carte microSD de la Switch : FAT32 ou exFAT"
court: "Préparer la carte microSD"
rubrique: "Installer et entretenir"
desc: "Quel format choisir pour la carte microSD d'une Switch pucée, pourquoi préférer le FAT32 à l'exFAT, et comment formater sans perdre de données."
seo: "Formater la carte SD Switch : FAT32 ou exFAT ?"
source: "Switch:ExFAT"
ordre: 40
---

La Switch accepte deux formats de carte. Pour une console pucée, l'un est nettement plus sûr.

## FAT32 : le format recommandé pour une Switch pucée
- Il fonctionne sur toutes les versions du système, sans mise à jour particulière.
- Il résiste mieux aux coupures : avec les homebrews qui écrivent beaucoup (RetroArch par exemple), c'est un vrai avantage.
- Sa seule limite, 4 Go par fichier, ne gêne pas l'usage courant.

## exFAT sur Switch : possible, mais plus fragile
- Le système de Nintendo a besoin d'une mise à jour spéciale pour le lire. Sans elle, la console réclame une mise à jour au démarrage.
- Son pilote est plus sujet à la **corruption de données**, surtout en cas d'extinction brutale ou de retrait de la carte.

## Comment formater la carte microSD en FAT32
1. **Copiez tout le contenu de la carte** sur un ordinateur.
2. Le plus simple : laissez **Hekate partitionner la carte** (Tools, puis Partition SD). Il la formate lui-même en FAT32.
3. Depuis Windows, l'outil intégré refuse le FAT32 au-delà de 32 Go : utilisez un utilitaire comme *guiformat*.

> [!WARNING]
> Pendant le partitionnement, Hekate ne met de côté qu'environ 1 Go de fichiers. Tout le reste est effacé : sauvegardez avant.

> [!NOTE]
> Choisir la carte elle-même (capacité, vitesse, contrefaçons) : voir [le guide de la carte microSD](/carte-sd.html).

a> **Le matériel pour préparer la carte** : [SanDisk Extreme microSDXC 256 Go](https://www.amazon.fr/dp/B07FCR3316?tag=switch098-21) et un [lecteur de cartes UGREEN 2 en 1](https://www.amazon.fr/dp/B07D1J88CF?tag=switch098-21) pour la formater depuis l'ordinateur.
