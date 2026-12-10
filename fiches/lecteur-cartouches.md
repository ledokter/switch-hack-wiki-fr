---
titre: "Switch hackée : le lecteur de cartouches ne marche plus"
court: "Lecteur de cartouches en panne"
rubrique: "Dépannage"
desc: "Pourquoi le lecteur de cartouches d'une Switch pucée cesse de fonctionner après certaines mises à jour, et comment le réparer sans intervention matérielle."
seo: "Switch qui ne lit plus les cartouches après un hack"
source: "Switch:Gamecard_Reader"
ordre: 160
---

Le lecteur de cartouches a son propre micrologiciel. Certaines mises à jour du système le modifient, et ce changement est **définitif**.

## Pourquoi la Switch ne lit plus les cartouches
Si l'un des deux systèmes (sysNAND ou emuNAND) a installé une mise à jour qui touche le lecteur, l'autre système, resté sur une version plus ancienne, ne sait plus le piloter. Les cartouches ne sont plus reconnues.

## Faire relire les cartouches à la Switch
- Mettez à jour le système resté en retard vers une version **au moins égale** à celle de l'autre.
- Sur l'emuNAND, utilisez [Daybreak](mettre-a-jour.html).

> [!WARNING]
> Un micrologiciel du lecteur mis à jour ne peut pas revenir en arrière. Gardez vos deux systèmes à des versions proches.

> [!NOTE]
> Si le lecteur ne fonctionne sur aucun des deux systèmes à jour, la panne est sans doute matérielle : voir [le dépannage](/depannage-picofly.html).
