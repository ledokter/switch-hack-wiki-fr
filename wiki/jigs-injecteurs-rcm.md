# Jig RCM et RCM Loader : passer la Switch en mode RCM

> Les accessoires pour mettre une Switch V1 en mode RCM et lancer Hekate : jig, injecteur autonome, Joy-Con modifié. Avantages et risques de chaque solution.

Source : https://switch.zap-info.com/wiki/jigs-injecteurs-rcm.html · mise à jour : 2026-12-09

Sur une V1 non patchée, il faut deux choses pour lancer Hekate sans puce : **entrer en mode RCM**, puis **envoyer le payload**.

## Entrer en mode RCM : le jig

Un jig est une petite pièce qui se glisse dans le rail du Joy-Con droit. Il relie deux contacts du rail, ce qui fait démarrer la console en mode RCM avec **Volume +** et le bouton marche.

| Solution | Avantages | Risques |
|---|---|---|
| **Jig du commerce** | Bon marché, sans modification | Se perd facilement |
| **Trombone plié** | Gratuit | Risque de court-circuit sur les mauvais contacts : déconseillé |
| **Joy-Con modifié** | Toujours sur soi | Modification définitive du Joy-Con : déconseillé |

## Envoyer le payload

- **Depuis un ordinateur** : avec TegraRCMGUI (voir [le message « smashed the stack »](https://switch.zap-info.com/wiki/tegrarcmgui-smashed-stack.html)).
- **Avec un injecteur autonome** : une clé USB-C qui envoie le payload seule dès qu'on la branche. Pratique en déplacement.
- **Depuis un téléphone Android** : avec une application d'injection et un câble USB-C.

Les V2, Lite et OLED ne peuvent pas entrer en mode RCM exploitable : elles demandent une puce. Lecture complémentaire : [Le RCMLoader (Hackintendo)](https://hackintendo.com/tutoriaux/switch/rcmloader/).

#### Dans la rubrique « Matériel »

[Toutes les fiches du wiki](https://switch.zap-info.com/wiki/)
