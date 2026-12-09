# Erreur fss0 Hekate : cause et solution

> Que signifie l'erreur fss0 de Hekate sur Switch, pourquoi elle apparaît après un partitionnement ou une mise à jour, et comment la corriger.

Source : https://switch.zap-info.com/wiki/erreur-fss0.html · mise à jour : 2026-12-09

Hekate affiche une erreur **fss0** quand il ne trouve pas les fichiers d'Atmosphère à lancer.

## Pourquoi

L'entrée de démarrage de `bootloader/hekate_ipl.ini` pointe vers `atmosphere/package3`. Si ce fichier manque ou est abîmé, Hekate s'arrête. Causes habituelles : - des fichiers d'Atmosphère non remis en place après un partitionnement ; - une copie interrompue ; - une version d'Atmosphère trop ancienne pour le système.

## La solution

1. Téléchargez la dernière version d'Atmosphère sur sa [page officielle](https://github.com/Atmosphere-NX/Atmosphere/releases).
2. Copiez son contenu à la racine de la carte en **remplaçant** les fichiers existants.
3. Vérifiez que `atmosphere/package3` est bien présent, puis redémarrez.

Si l'erreur persiste, vérifiez la carte elle-même : voir [Carte microSD corrompue](https://switch.zap-info.com/wiki/carte-sd-corrompue.html).

#### Dans la rubrique « Dépannage »

- [Lecteur de cartouches en panne](https://switch.zap-info.com/wiki/lecteur-cartouches.html)
- [Pilote RCM (Zadig)](https://switch.zap-info.com/wiki/pilote-rcm-zadig.html)
- [Message « smashed the stack »](https://switch.zap-info.com/wiki/tegrarcmgui-smashed-stack.html)
- [Carte microSD corrompue](https://switch.zap-info.com/wiki/carte-sd-corrompue.html)
- [Écran noir après la puce](https://switch.zap-info.com/wiki/ecran-noir-apres-puce.html)
- [Débricker sans sauvegarde](https://switch.zap-info.com/wiki/debricker-sans-sauvegarde.html)

[Toutes les fiches du wiki](https://switch.zap-info.com/wiki/)
