---
titre: "Le PC ne détecte pas la Switch en mode RCM : pilote Zadig"
court: "Pilote RCM (Zadig)"
rubrique: "Dépannage"
desc: "Réparer le pilote USB quand Windows ne détecte pas une Switch en mode RCM : installation du bon pilote avec Zadig."
seo: "Zadig : installer le pilote RCM de la Switch (APX)"
source: "Switch:Zadig"
ordre: 170
---

> [!NOTE]
> **Concerne uniquement les Switch V1 non patchées** (exploit RCM, sans puce). Une console équipée d'une puce Picofly démarre Hekate toute seule : ni jig, ni injecteur, ni pilote RCM ne sont nécessaires. Pour savoir si votre console est patchée : [vérifier son numéro de série](/diy.html#verif).

Pour envoyer un payload à une Switch en mode RCM, Windows a besoin d'un **pilote USB** adapté. S'il manque ou s'il est mauvais, l'injecteur ne voit pas la console.

## Vérifier d'abord le mode RCM et le câble
- La console est bien en [mode RCM](/wiki/jigs-injecteurs-rcm.html) : écran noir, aucun logo.
- Le câble USB-C transfère des données (certains câbles ne font que charger).
- Essayez un autre port USB de l'ordinateur.

## Installer le pilote RCM avec Zadig
1. Téléchargez [Zadig](https://zadig.akeo.ie/) et lancez-le.
2. Branchez la console en mode RCM.
3. Dans la liste, choisissez **APX** (cochez *List All Devices* dans *Options* s'il n'apparaît pas).
4. Sélectionnez le pilote **libusbK**, puis cliquez sur **Install Driver**.
5. Relancez l'injecteur (TegraRCMGUI par exemple).

> [!NOTE]
> Le mode RCM ne concerne que les V1 non patchées. Voir [Le test qui tranche](/diy.html#test-rcm).
