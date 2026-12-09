# Hekate, Atmosphère, Exosphère : qui fait quoi sur Switch

> Le rôle de chaque brique logicielle d'une Switch pucée : Hekate (menu de démarrage), Atmosphère (système modifié) et Exosphère (sécurité).

Source : https://switch.zap-info.com/wiki/hekate-atmosphere-exosphere.html · mise à jour : 2026-12-09

Trois noms reviennent sans cesse. Ils ne font pas la même chose.

| Brique | Rôle | Quand elle agit |
|---|---|---|
| **Hekate** | Menu de démarrage et boîte à outils : choix du système, création de l'emuNAND, sauvegardes, partitionnement. | Juste après l'allumage, avant tout système. |
| **Atmosphère** | Système modifié (*custom firmware* ) : il modifie le système Nintendo à la volée pour lancer les homebrews. | Pendant que la console tourne. |
| **Exosphère** | Composant d'Atmosphère qui gère la zone sécurisée du processeur. Il peut masquer le numéro de série de la console. | Dès le lancement d'Atmosphère. |

## Dans quel ordre

1. La puce (ou le [mode RCM](https://switch.zap-info.com/wiki/jigs-injecteurs-rcm.html) sur une V1 non patchée) lance **Hekate**.
2. Vous choisissez une entrée de démarrage : Atmosphère sur l'emuNAND, ou le système d'origine.
3. **Atmosphère** démarre, avec **Exosphère** et le blocage des serveurs Nintendo.

## Pour aller plus loin

- [Le guide complet de Hekate](https://switch.zap-info.com/hekate-switch.html)
- [Le guide complet d'Atmosphère](https://switch.zap-info.com/atmosphere-switch.html)

#### Dans la rubrique « Comprendre »

- [sysNAND et emuNAND](https://switch.zap-info.com/wiki/sysnand-emunand.html)
- [Éviter le bannissement](https://switch.zap-info.com/wiki/eviter-bannissement.html)

[Toutes les fiches du wiki](https://switch.zap-info.com/wiki/)
