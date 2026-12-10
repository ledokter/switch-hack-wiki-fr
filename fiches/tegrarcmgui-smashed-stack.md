---
titre: "TegraRCMGUI se fige ou affiche « smashed the stack »"
court: "Message « smashed the stack »"
rubrique: "Dépannage"
desc: "Comprendre les messages de TegraRCMGUI lors de l'injection d'un payload sur Switch : « smashed the stack with 0x0000 bytes », injecteur figé, console non détectée."
seo: "TegraRCMGUI : « smashed the stack » et injection bloquée"
ordre: 180
---

> [!NOTE]
> **Concerne uniquement les Switch V1 non patchées** (exploit RCM, sans puce). Une console équipée d'une puce Picofly démarre Hekate toute seule : ni jig, ni injecteur, ni pilote RCM ne sont nécessaires. Pour savoir si votre console est patchée : [vérifier son numéro de série](/diy.html#verif).

TegraRCMGUI envoie le payload Hekate à une V1 en mode RCM. Son message dit si la console est exploitable.

| Ce que vous voyez | Ce que ça veut dire | Que faire |
|---|---|---|
| Hekate s'affiche sur la console | Console **non patchée** | Rien : l'injection a marché. |
| « smashed the stack with 0x0000 bytes » | Console **patchée** : la faille est bouchée | Une puce est nécessaire. |
| TegraRCMGUI se fige | Problème de liaison USB | Changez de câble USB-C ou de port. |
| Console non détectée | Pas en mode RCM, ou pilote absent | Voir [Pilote RCM](pilote-rcm-zadig.html). |

> [!NOTE]
> Le test complet pas à pas : [Le test qui tranche (V1 uniquement)](/diy.html#test-rcm). Lecture complémentaire : [Savoir si sa Switch est compatible RCM (Hackintendo)](https://hackintendo.com/tutoriaux/switch/compatibilite_rcm/).
