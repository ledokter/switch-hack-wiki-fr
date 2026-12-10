---
titre: "Hekate, Atmosphère et Exosphère : qui fait quoi sur Switch"
court: "Hekate, Atmosphère, Exosphère"
rubrique: "Comprendre"
desc: "Le rôle de chaque brique logicielle d'une Switch pucée : Hekate (menu de démarrage), Atmosphère (système modifié) et Exosphère (sécurité)."
seo: "Hekate, Atmosphère, Exosphère : qui fait quoi sur Switch"
ordre: 20
---

Trois noms reviennent sans cesse. Ils ne font pas la même chose.

| Brique | Rôle | Quand elle agit |
|---|---|---|
| **Hekate** | Menu de démarrage et boîte à outils : choix du système, création de l'emuNAND, sauvegardes, partitionnement. | Juste après l'allumage, avant tout système. |
| **Atmosphère** | Système modifié (*custom firmware*) : il modifie le système Nintendo à la volée pour lancer les homebrews. | Pendant que la console tourne. |
| **Exosphère** | Composant d'Atmosphère qui gère la zone sécurisée du processeur. Il peut masquer le numéro de série de la console. | Dès le lancement d'Atmosphère. |

## Dans quel ordre démarrent Hekate, Atmosphère et Exosphère
1. La puce (ou le [mode RCM](/wiki/jigs-injecteurs-rcm.html) sur une V1 non patchée) lance **Hekate**.
2. Vous choisissez une entrée de démarrage : Atmosphère sur l'emuNAND, ou le système d'origine.
3. **Atmosphère** démarre, avec **Exosphère** et le blocage des serveurs Nintendo.

## Guides complets sur Hekate et Atmosphère
- [Le guide complet de Hekate](/hekate-switch.html)
- [Le guide complet d'Atmosphère](/atmosphere-switch.html)
