---
titre: "Erreur « fss0 » au démarrage de Hekate"
court: "Erreur fss0"
rubrique: "Dépannage"
desc: "Que signifie l'erreur fss0 de Hekate sur Switch, pourquoi elle apparaît après un partitionnement ou une mise à jour, et comment la corriger."
seo: "Erreur fss0 Hekate : cause et solution"
ordre: 150
---

Hekate affiche une erreur **fss0** quand il ne trouve pas les fichiers d'Atmosphère à lancer.

## Pourquoi l'erreur fss0 apparaît
L'entrée de démarrage de `bootloader/hekate_ipl.ini` pointe vers `atmosphere/package3`. Si ce fichier manque ou est abîmé, Hekate s'arrête. Causes habituelles :
- des fichiers d'Atmosphère non remis en place après un partitionnement ;
- une copie interrompue ;
- une version d'Atmosphère trop ancienne pour le système.

## Corriger l'erreur fss0
1. Téléchargez la dernière version d'Atmosphère sur sa [page officielle](https://github.com/Atmosphere-NX/Atmosphere/releases).
2. Copiez son contenu à la racine de la carte en **remplaçant** les fichiers existants.
3. Vérifiez que `atmosphere/package3` est bien présent, puis redémarrez.

> [!NOTE]
> Si l'erreur persiste, vérifiez la carte elle-même : voir [Carte microSD corrompue](carte-sd-corrompue.html).
