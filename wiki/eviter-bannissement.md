# Éviter le ban Switch : DNS-MITM et Exosphère (fin de 90DNS)

> Comment réduire le risque de bannissement d'une Switch pucée : blocage DNS-MITM, masquage du numéro de série par Exosphère et règles d'usage.

Source : https://switch.zap-info.com/wiki/eviter-bannissement.html · mise à jour : 2026-12-09

Nintendo peut bannir une console qui se connecte à ses serveurs avec des traces de modification. Le risque se maîtrise avec deux protections et quelques règles.

## Protection 1 : le blocage DNS-MITM

Atmosphère intègre un blocage qui redirige les adresses des serveurs Nintendo vers nulle part. Sur l'emuNAND, il est **actif par défaut**. Ne le désactivez pas : le message « connexion impossible » sur l'emuNAND est le comportement voulu.

## Protection 2 : masquer le numéro de série

Exosphère peut cacher le numéro de série de la console sur l'emuNAND. Même en cas de connexion accidentelle, Nintendo ne peut pas savoir quelle console bannir. Dans le fichier `exosphere.ini` à la racine de la carte :

```
[exosphere]
blank_prodinfo_sysmmc=0
blank_prodinfo_emummc=1
```

Ne mettez jamais `blank_prodinfo_sysmmc=1`: le système d'origine ne pourrait plus se connecter normalement.

## Les règles d'usage

- **Sur la sysNAND** : rien de non officiel, jamais d'Atmosphère. C'est elle qui va en ligne.
- **Sur l'emuNAND** : jamais de compte Nintendo lié, jamais d'eShop ni de jeu en ligne.
- **Les cheats** uniquement hors ligne : voir [Cheats et risques](https://switch.zap-info.com/wiki/cheats.html).

Les anciennes méthodes **90DNS** et **Incognito** ne sont plus recommandées : le blocage DNS-MITM et Exosphère les remplacent.

#### Dans la rubrique « Comprendre »

- [sysNAND et emuNAND](https://switch.zap-info.com/wiki/sysnand-emunand.html)
- [Hekate, Atmosphère, Exosphère](https://switch.zap-info.com/wiki/hekate-atmosphere-exosphere.html)

[Toutes les fiches du wiki](https://switch.zap-info.com/wiki/)
