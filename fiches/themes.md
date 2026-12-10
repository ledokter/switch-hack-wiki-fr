---
titre: "Installer des thèmes personnalisés sur Switch"
court: "Thèmes personnalisés"
rubrique: "Utiliser"
desc: "Installer des thèmes personnalisés sur une Switch pucée avec Themezer-NX ou NXThemesInstaller, et réparer une console qui plante après un thème."
seo: "Thèmes Switch : installer avec NXThemes et Themezer"
source: "Switch:Custom_themes"
ordre: 120
---

Atmosphère permet de changer l'apparence du menu principal : couleurs, fonds, disposition.

## Deux outils : Themezer-NX et NXThemesInstaller
| Outil | Usage |
|---|---|
| **Themezer-NX** | Parcourir et installer des thèmes directement depuis la console. |
| **NXThemesInstaller** | Installer des thèmes téléchargés sur la carte (fichiers `.nxtheme`). |

## Installer un thème avec NXThemesInstaller
1. Copiez les fichiers `.nxtheme` dans le dossier `themes` de la carte.
2. Lancez NXThemesInstaller depuis le menu des homebrews.
3. Choisissez la partie du menu à modifier, puis le thème.
4. Redémarrez la console.

## La Switch plante au démarrage après un thème
Le thème n'est pas compatible avec la version du système. Supprimez le dossier `atmosphere/contents/0100000000001000` de la carte depuis un ordinateur : le menu d'origine revient.

> [!WARNING]
> Après une mise à jour du système, réinstallez vos thèmes : les anciens peuvent faire planter la console.
