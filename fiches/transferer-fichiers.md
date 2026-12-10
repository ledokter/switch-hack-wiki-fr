---
titre: "Transférer des fichiers sur Switch sans retirer la carte microSD"
court: "Transférer des fichiers"
rubrique: "Utiliser"
desc: "Deux façons de copier des fichiers vers une Switch pucée sans retirer la carte microSD : par câble USB avec Hekate, ou sans fil par FTP."
seo: "Transférer des fichiers sur Switch : USB Hekate et FTP"
source: "Switch:FTP"
ordre: 100
---

Retirer la carte microSD à chaque copie use son logement et augmente le risque de corruption. Deux méthodes l'évitent.

## Par câble USB : le mode USB de Hekate
1. Branchez la console à l'ordinateur en USB-C.
2. Dans Hekate : **Tools**, puis **USB Tools**, puis **SD Card**.
3. La carte apparaît comme une clé USB. Copiez vos fichiers, puis **éjectez-la proprement** avant de débrancher.

## Sans fil : transfert FTP avec ftpd
Sur le même réseau Wi-Fi, un serveur FTP sur la console permet de copier des fichiers depuis l'ordinateur.
1. Installez l'application **ftpd** sur la console, depuis le Homebrew App Store par exemple.
2. Lancez-la : elle affiche l'adresse IP et le port à utiliser.
3. Sur l'ordinateur, connectez un client FTP (FileZilla, WinSCP) à cette adresse.

> [!NOTE]
> Le FTP est plus lent que le câble : réservez-le aux petits fichiers.
