# Contribuer au wiki du hack Switch

Ce wiki est communautaire : chacun peut corriger une fiche, la mettre à jour après une nouvelle version d'Atmosphère ou de Hekate, ou proposer une nouvelle fiche. Chaque proposition est **relue avant publication**. Une fois acceptée, elle est publiée automatiquement sur [switch.zap-info.com/wiki/](https://switch.zap-info.com/wiki/), généralement dans l'heure.

## Quatre façons de contribuer

1. **Sans compte GitHub** : utilisez le [formulaire de contribution du site](https://switch.zap-info.com/contribuer.html). Votre proposition arrive ici sous forme d'issue (étiquette « via le site »).
2. **Signaler une erreur** : ouvrez une [issue « Erreur dans une fiche »](../../issues/new?template=erreur.yml). Pas besoin de savoir utiliser Git.
3. **Corriger une fiche** : sur GitHub, ouvrez le fichier dans `fiches/`, cliquez sur le crayon (« Edit »), faites la modification, puis « Propose changes ». GitHub crée la proposition (*pull request*) pour vous. Le lien « Modifier cette fiche sur GitHub » en bas de chaque fiche du site y mène directement.
4. **Proposer une nouvelle fiche** : ouvrez d'abord une [issue « Nouvelle fiche »](../../issues/new?template=nouvelle-fiche.yml) pour vérifier qu'elle n'existe pas déjà, puis créez le fichier `fiches/nom-de-la-fiche.md`.

## Les règles éditoriales

Ce sont celles de la [méthode éditoriale du site](https://switch.zap-info.com/methode.html) :

- **Sources primaires.** Toute information technique (procédure, compatibilité, numéro de version, plage de numéros de série) doit venir de la documentation des projets : [Atmosphère](https://github.com/Atmosphere-NX/Atmosphere), [Hekate](https://github.com/CTCaer/hekate), [NH Switch Guide](https://switch.hacks.guide/), [guide.nx-modchip.info](https://guide.nx-modchip.info/), [Switchroot](https://wiki.switchroot.org/). Citez votre source dans la proposition.
- **Risques en clair.** Ne présentez jamais une manipulation comme sans risque. Le risque de bannissement n'est jamais nul.
- **Ton neutre.** Pas de superlatifs, pas de promesses, pas de « meilleur » sans critère.
- **Aucun contenu sur l'obtention de jeux.** Pas de boutiques de titres, de ROM, de liens de téléchargement de jeux. Le wiki couvre les homebrews, les sauvegardes de vos propres jeux, la réparation et la maintenance. Une vérification automatique refuse les termes concernés.
- **Pas de lien commercial.** Les encadrés de produits (`a> `) sont gérés par l'éditeur du site ; une proposition qui ajoute un lien affilié est refusée.
- **Pas d'emoji, pas de HTML** : du Markdown simple.
- **Français correct**, avec les accents. Une question par fiche, des fiches courtes.

## Format d'une fiche

```markdown
---
titre: "Créer une emuNAND (emuMMC) avec Hekate"
court: "Créer l'emuNAND"
rubrique: "Installer et entretenir"
desc: "Les étapes pour créer l'emuNAND d'une Switch pucée avec Hekate : partitionnement, création, premier démarrage et erreurs courantes."
seo: "Créer une emuNAND (emuMMC) avec Hekate : tuto Switch"
ordre: 50
---

Un paragraphe d'introduction.

## Un intertitre explicite

Le texte, en Markdown.

> [!WARNING]
> Un avertissement important (affiché en encadré rouge).

> [!NOTE]
> Une information utile (affichée en encadré bleu).
```

| Champ | Rôle | Contrainte |
|---|---|---|
| `titre` | Titre affiché (H1) | une question ou une tâche précise |
| `court` | Nom dans les menus | 40 caractères au plus |
| `rubrique` | Classement | `Comprendre`, `Installer et entretenir`, `Utiliser`, `Dépannage` ou `Matériel` |
| `desc` | Résumé pour les moteurs | 70 à 165 caractères |
| `seo` | Titre de l'onglet et de Google | 25 à 65 caractères |
| `ordre` | Place dans la rubrique | nombre entier (10, 20, 30…) |
| `source` | Facultatif : page adaptée de wiki.hacks.guide | ex. `Switch:FTP` |

- Le nom du fichier devient l'adresse : `fiches/erreur-fss0.md` → `/wiki/erreur-fss0.html`. Minuscules, chiffres et tirets.
- Pas de titre `#` dans le corps : il vient du champ `titre`. Les intertitres sont en `##`.
- Lien vers une autre fiche : `[texte](erreur-fss0.html)`. Lien vers un guide du site : `[texte](/hekate-switch.html)`.
- Encadrés : seulement `> [!WARNING]` et `> [!NOTE]`, sur une ou plusieurs lignes commençant par `>`.

## Vérifier avant de proposer

```sh
python3 outils/wiki.py verifier fiches
```

La même vérification tourne automatiquement sur chaque proposition. Elle contrôle le format, les longueurs, les liens entre fiches, les contenus refusés et les liens commerciaux.

## Licence des contributions

En proposant une modification, vous acceptez qu'elle soit publiée sous licence [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr), comme le reste des fiches. L'historique de GitHub garde la trace de chaque contributeur.
