---
titre: "Désinstaller Atmosphère et le CFW d'une Switch"
court: "Désinstaller le CFW"
rubrique: "Installer et entretenir"
desc: "Comment revenir à une Switch d'origine : avec ou sans sauvegarde de NAND, et ce qu'il faut nettoyer sur la carte microSD."
seo: "Désinstaller Atmosphère et le CFW de sa Switch"
source: "Switch:Uninstall_CFW_with_no_NAND_backup"
ordre: 80
---

Comme Atmosphère tourne sur l'emuNAND, la mémoire interne n'est en principe jamais modifiée. Désinstaller consiste surtout à **ne plus démarrer** le système modifié.

## Cas simple : CFW uniquement sur l'emuNAND
1. Démarrez le système d'origine depuis Hekate.
2. Sauvegardez puis supprimez de la carte les dossiers `atmosphere`, `bootloader`, `switch` et les fichiers `payload.bin`, `exosphere.ini`, `hbmenu.nro`.
3. Sur une console pucée, la puce reste en place. Pour un retour complet à l'origine, faites-la retirer par un professionnel.

## Désinstaller le CFW avec une sauvegarde de NAND
Si la sysNAND a été modifiée, restaurez votre sauvegarde depuis Hekate (**Tools**, puis **Restore eMMC**) : BOOT0 & BOOT1, puis RAW GPP.

## Désinstaller le CFW sans sauvegarde de NAND
L'outil **TegraExplorer** propose un script **SystemWipe** qui remet la console à zéro, comme une réinitialisation d'usine. Toutes les données sont effacées. Supprimez ensuite les dossiers listés plus haut.

> [!WARNING]
> SystemWipe efface les jeux installés et les sauvegardes non synchronisées. Faites-le seulement si la sysNAND pose problème.
