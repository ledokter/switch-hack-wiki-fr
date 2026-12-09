# Désinstaller Atmosphère et le CFW de sa Switch

> Comment revenir à une Switch d'origine : avec ou sans sauvegarde de NAND, et ce qu'il faut nettoyer sur la carte microSD.

Source : https://switch.zap-info.com/wiki/desinstaller-cfw.html · mise à jour : 2026-12-09

Comme Atmosphère tourne sur l'emuNAND, la mémoire interne n'est en principe jamais modifiée. Désinstaller consiste surtout à **ne plus démarrer** le système modifié.

## Cas simple : CFW uniquement sur l'emuNAND

1. Démarrez le système d'origine depuis Hekate.
2. Sauvegardez puis supprimez de la carte les dossiers `atmosphere`, `bootloader`, `switch` et les fichiers `payload.bin`, `exosphere.ini`, `hbmenu.nro`.
3. Sur une console pucée, la puce reste en place. Pour un retour complet à l'origine, faites-la retirer par un professionnel.

## Avec une sauvegarde de NAND

Si la sysNAND a été modifiée, restaurez votre sauvegarde depuis Hekate (**Tools**, puis **Restore eMMC**) : BOOT0 & BOOT1, puis RAW GPP.

## Sans sauvegarde de NAND

L'outil **TegraExplorer** propose un script **SystemWipe** qui remet la console à zéro, comme une réinitialisation d'usine. Toutes les données sont effacées. Supprimez ensuite les dossiers listés plus haut.

SystemWipe efface les jeux installés et les sauvegardes non synchronisées. Faites-le seulement si la sysNAND pose problème.

#### Dans la rubrique « Installer et entretenir »

- [Préparer la carte microSD](https://switch.zap-info.com/wiki/preparer-carte-microsd.html)
- [Créer l'emuNAND](https://switch.zap-info.com/wiki/creer-emunand.html)
- [Sauvegarder la NAND et les clés](https://switch.zap-info.com/wiki/sauvegarder-nand-cles.html)
- [Mettre à jour](https://switch.zap-info.com/wiki/mettre-a-jour.html)
- [Gérer l'emuNAND depuis un PC](https://switch.zap-info.com/wiki/emunand-depuis-pc.html)

[Toutes les fiches du wiki](https://switch.zap-info.com/wiki/)

Fiche adaptée en français de [wiki.hacks.guide](https://wiki.hacks.guide/wiki/Switch:Uninstall_CFW_with_no_NAND_backup), sous licence [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr). Cette fiche est diffusée sous la même licence.
