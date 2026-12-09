# TegraRCMGUI : « smashed the stack » et injection bloquée

> Comprendre les messages de TegraRCMGUI lors de l'injection d'un payload sur Switch : « smashed the stack with 0x0000 bytes », injecteur figé, console non détectée.

Source : https://switch.zap-info.com/wiki/tegrarcmgui-smashed-stack.html · mise à jour : 2026-12-09

TegraRCMGUI envoie le payload Hekate à une V1 en mode RCM. Son message dit si la console est exploitable.

| Ce que vous voyez | Ce que ça veut dire | Que faire |
|---|---|---|
| Hekate s'affiche sur la console | Console **non patchée** | Rien : l'injection a marché. |
| « smashed the stack with 0x0000 bytes » | Console **patchée** : la faille est bouchée | Une puce est nécessaire. |
| TegraRCMGUI se fige | Problème de liaison USB | Changez de câble USB-C ou de port. |
| Console non détectée | Pas en mode RCM, ou pilote absent | Voir [Pilote RCM](https://switch.zap-info.com/wiki/pilote-rcm-zadig.html). |

Le test complet pas à pas : [Le test qui tranche (V1 uniquement)](https://switch.zap-info.com/diy.html#test-rcm). Lecture complémentaire : [Savoir si sa Switch est compatible RCM (Hackintendo)](https://hackintendo.com/tutoriaux/switch/compatibilite_rcm/).

#### Dans la rubrique « Dépannage »

- [Erreur fss0](https://switch.zap-info.com/wiki/erreur-fss0.html)
- [Lecteur de cartouches en panne](https://switch.zap-info.com/wiki/lecteur-cartouches.html)
- [Pilote RCM (Zadig)](https://switch.zap-info.com/wiki/pilote-rcm-zadig.html)
- [Carte microSD corrompue](https://switch.zap-info.com/wiki/carte-sd-corrompue.html)
- [Écran noir après la puce](https://switch.zap-info.com/wiki/ecran-noir-apres-puce.html)
- [Débricker sans sauvegarde](https://switch.zap-info.com/wiki/debricker-sans-sauvegarde.html)

[Toutes les fiches du wiki](https://switch.zap-info.com/wiki/)
