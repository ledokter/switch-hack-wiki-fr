---
titre: "Éviter le bannissement sur une Switch hackée : les bons réglages"
court: "Éviter le bannissement"
rubrique: "Comprendre"
desc: "Comment réduire le risque de bannissement d'une Switch pucée : blocage DNS-MITM, masquage du numéro de série par Exosphère et règles d'usage."
seo: "Éviter le ban Switch : DNS-MITM et Exosphère (fin de 90DNS)"
ordre: 30
---

Nintendo peut bannir une console qui se connecte à ses serveurs avec des traces de modification. Deux protections et quelques règles réduisent fortement ce risque, sans jamais l'annuler : Nintendo fait évoluer sa détection sans préavis.

## Protection 1 : bloquer les serveurs Nintendo avec DNS-MITM
Atmosphère intègre un blocage qui redirige les adresses des serveurs Nintendo vers nulle part. Sur l'emuNAND, il est **actif par défaut**. Ne le désactivez pas : le message « connexion impossible » sur l'emuNAND est le comportement voulu.

## Protection 2 : masquer le numéro de série avec Exosphère
Exosphère peut cacher le numéro de série de la console sur l'emuNAND. Même en cas de connexion accidentelle, Nintendo ne peut pas savoir quelle console bannir. Dans le fichier `exosphere.ini` à la racine de la carte :

```
[exosphere]
blank_prodinfo_sysmmc=0
blank_prodinfo_emummc=1
```

> [!WARNING]
> Ne mettez jamais `blank_prodinfo_sysmmc=1` : le système d'origine ne pourrait plus se connecter normalement.

## Les règles d'usage pour limiter le risque de bannissement
- **Sur la sysNAND** : rien de non officiel, jamais d'Atmosphère. C'est elle qui va en ligne.
- **Sur l'emuNAND** : jamais de compte Nintendo lié, jamais d'eShop ni de jeu en ligne.
- **Les cheats** uniquement hors ligne : voir [Cheats et risques](cheats.html).

> [!NOTE]
> Les anciennes méthodes **90DNS** et **Incognito** ne sont plus recommandées : le blocage DNS-MITM et Exosphère les remplacent.
