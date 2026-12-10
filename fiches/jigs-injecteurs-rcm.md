---
titre: "Jigs et injecteurs RCM pour Switch V1"
court: "Jigs et injecteurs RCM"
rubrique: "Matériel"
desc: "Les accessoires pour mettre une Switch V1 en mode RCM et lancer Hekate : jig, injecteur autonome, Joy-Con modifié. Avantages et risques de chaque solution."
seo: "Jig RCM et RCM Loader : passer la Switch en mode RCM"
ordre: 220
---

> [!NOTE]
> **Concerne uniquement les Switch V1 non patchées** (exploit RCM, sans puce). Une console équipée d'une puce Picofly démarre Hekate toute seule : ni jig, ni injecteur, ni pilote RCM ne sont nécessaires. Pour savoir si votre console est patchée : [vérifier son numéro de série](/diy.html#verif).

Sur une V1 non patchée, il faut deux choses pour lancer Hekate sans puce : **entrer en mode RCM**, puis **envoyer le payload**.

## Entrer en mode RCM avec un jig
Un jig est une petite pièce qui se glisse dans le rail du Joy-Con droit. Il relie deux contacts du rail, ce qui fait démarrer la console en mode RCM avec **Volume +** et le bouton marche.

| Solution | Avantages | Risques |
|---|---|---|
| **Jig du commerce** | Bon marché, sans modification | Se perd facilement |
| **Trombone plié** | Gratuit | Risque de court-circuit sur les mauvais contacts : déconseillé |
| **Joy-Con modifié** | Toujours sur soi | Modification définitive du Joy-Con : déconseillé |

## Envoyer le payload Hekate : PC, injecteur ou téléphone
- **Depuis un ordinateur** : avec TegraRCMGUI (voir [le message « smashed the stack »](tegrarcmgui-smashed-stack.html)).
- **Avec un injecteur autonome** : une clé USB-C qui envoie le payload seule dès qu'on la branche. Pratique en déplacement.
- **Depuis un téléphone Android** : avec une application d'injection et un câble USB-C.

a> **Le bon câble** : un [câble USB-A vers USB-C de données](https://www.amazon.fr/s?k=c%C3%A2ble+USB-A+USB-C+donn%C3%A9es+3.1&tag=switch098-21). Beaucoup d'échecs de TegraRCMGUI viennent d'un câble de charge seule.

> [!NOTE]
> Les V2, Lite et OLED ne peuvent pas entrer en mode RCM exploitable : elles demandent une puce. Lecture complémentaire : [Le RCMLoader (Hackintendo)](https://hackintendo.com/tutoriaux/switch/rcmloader/).
