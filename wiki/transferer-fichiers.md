# Transférer des fichiers sur Switch : USB Hekate et FTP

> Deux façons de copier des fichiers vers une Switch pucée sans retirer la carte microSD : par câble USB avec Hekate, ou sans fil par FTP.

Source : https://switch.zap-info.com/wiki/transferer-fichiers.html · mise à jour : 2026-12-09

Retirer la carte microSD à chaque copie use son logement et augmente le risque de corruption. Deux méthodes l'évitent.

## Par câble : les outils USB de Hekate

1. Branchez la console à l'ordinateur en USB-C.
2. Dans Hekate : **Tools**, puis **USB Tools**, puis **SD Card**.
3. La carte apparaît comme une clé USB. Copiez vos fichiers, puis **éjectez-la proprement** avant de débrancher.

## Sans fil : FTP

Sur le même réseau Wi-Fi, un serveur FTP sur la console permet de copier des fichiers depuis l'ordinateur. 1. Installez l'application **ftpd** sur la console, depuis le Homebrew App Store par exemple. 2. Lancez-la : elle affiche l'adresse IP et le port à utiliser. 3. Sur l'ordinateur, connectez un client FTP (FileZilla, WinSCP) à cette adresse.

Le FTP est plus lent que le câble : réservez-le aux petits fichiers.

#### Dans la rubrique « Utiliser »

- [Sauvegarder ses parties](https://switch.zap-info.com/wiki/sauvegardes-de-jeux.html)
- [Thèmes personnalisés](https://switch.zap-info.com/wiki/themes.html)
- [Cheats et risques](https://switch.zap-info.com/wiki/cheats.html)
- [Homebrew App Store](https://switch.zap-info.com/wiki/homebrew-app-store.html)

[Toutes les fiches du wiki](https://switch.zap-info.com/wiki/)

Fiche adaptée en français de [wiki.hacks.guide](https://wiki.hacks.guide/wiki/Switch:FTP), sous licence [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr). Cette fiche est diffusée sous la même licence.
