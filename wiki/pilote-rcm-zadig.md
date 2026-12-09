# Zadig : installer le pilote RCM de la Switch (APX)

> Réparer le pilote USB quand Windows ne détecte pas une Switch en mode RCM : installation du bon pilote avec Zadig.

Source : https://switch.zap-info.com/wiki/pilote-rcm-zadig.html · mise à jour : 2026-12-09

Pour envoyer un payload à une Switch en mode RCM, Windows a besoin d'un **pilote USB** adapté. S'il manque ou s'il est mauvais, l'injecteur ne voit pas la console.

## Vérifier d'abord

- La console est bien en [mode RCM](https://switch.zap-info.com/wiki/jigs-injecteurs-rcm.html) : écran noir, aucun logo.
- Le câble USB-C transfère des données (certains câbles ne font que charger).
- Essayez un autre port USB de l'ordinateur.

## Installer le pilote avec Zadig

1. Téléchargez [Zadig](https://zadig.akeo.ie/) et lancez-le.
2. Branchez la console en mode RCM.
3. Dans la liste, choisissez **APX** (cochez *List All Devices* dans *Options* s'il n'apparaît pas).
4. Sélectionnez le pilote **libusbK**, puis cliquez sur **Install Driver**.
5. Relancez l'injecteur (TegraRCMGUI par exemple).

Le mode RCM ne concerne que les V1 non patchées. Voir [Le test qui tranche](https://switch.zap-info.com/diy.html#test-rcm).

#### Dans la rubrique « Dépannage »

- [Erreur fss0](https://switch.zap-info.com/wiki/erreur-fss0.html)
- [Lecteur de cartouches en panne](https://switch.zap-info.com/wiki/lecteur-cartouches.html)
- [Message « smashed the stack »](https://switch.zap-info.com/wiki/tegrarcmgui-smashed-stack.html)
- [Carte microSD corrompue](https://switch.zap-info.com/wiki/carte-sd-corrompue.html)
- [Écran noir après la puce](https://switch.zap-info.com/wiki/ecran-noir-apres-puce.html)
- [Débricker sans sauvegarde](https://switch.zap-info.com/wiki/debricker-sans-sauvegarde.html)

[Toutes les fiches du wiki](https://switch.zap-info.com/wiki/)

Fiche adaptée en français de [wiki.hacks.guide](https://wiki.hacks.guide/wiki/Switch:Zadig), sous licence [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr). Cette fiche est diffusée sous la même licence.
