# Switch qui ne lit plus les cartouches après un hack

> Pourquoi le lecteur de cartouches d'une Switch pucée cesse de fonctionner après certaines mises à jour, et comment le réparer sans intervention matérielle.

Source : https://switch.zap-info.com/wiki/lecteur-cartouches.html · mise à jour : 2026-12-09

Le lecteur de cartouches a son propre micrologiciel. Certaines mises à jour du système le modifient, et ce changement est **définitif**.

## La cause

Si l'un des deux systèmes (sysNAND ou emuNAND) a installé une mise à jour qui touche le lecteur, l'autre système, resté sur une version plus ancienne, ne sait plus le piloter. Les cartouches ne sont plus reconnues.

## La solution

- Mettez à jour le système resté en retard vers une version **au moins égale** à celle de l'autre.
- Sur l'emuNAND, utilisez [Daybreak](https://switch.zap-info.com/wiki/mettre-a-jour.html).

Un micrologiciel du lecteur mis à jour ne peut pas revenir en arrière. Gardez vos deux systèmes à des versions proches.

Si le lecteur ne fonctionne sur aucun des deux systèmes à jour, la panne est sans doute matérielle : voir [le dépannage](https://switch.zap-info.com/depannage-picofly.html).

#### Dans la rubrique « Dépannage »

- [Erreur fss0](https://switch.zap-info.com/wiki/erreur-fss0.html)
- [Pilote RCM (Zadig)](https://switch.zap-info.com/wiki/pilote-rcm-zadig.html)
- [Message « smashed the stack »](https://switch.zap-info.com/wiki/tegrarcmgui-smashed-stack.html)
- [Carte microSD corrompue](https://switch.zap-info.com/wiki/carte-sd-corrompue.html)
- [Écran noir après la puce](https://switch.zap-info.com/wiki/ecran-noir-apres-puce.html)
- [Débricker sans sauvegarde](https://switch.zap-info.com/wiki/debricker-sans-sauvegarde.html)

[Toutes les fiches du wiki](https://switch.zap-info.com/wiki/)

Fiche adaptée en français de [wiki.hacks.guide](https://wiki.hacks.guide/wiki/Switch:Gamecard_Reader), sous licence [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr). Cette fiche est diffusée sous la même licence.
