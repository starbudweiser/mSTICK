# mSTICK, guide utilisateur

Version 1.1.5. [English version](USER_GUIDE_EN.md)

mSTICK pose des notes sur le bureau du Mac. Elles sont chiffrées sur le disque, s'empilent et se rappellent au clavier. Elle demande macOS 14 ou plus et un Mac Apple Silicon.

## Installer

Téléchargez `mSTICK.zip` depuis la page Releases du dépôt, dézippez-le et glissez `mSTICK.app` dans Applications. L'appli vit dans la barre des menus, sans icône dans le Dock. Son menu donne : Nouvelle note, Fan, Peek, Bibliothèque, Masquer toutes les notes, Réglages, recherche de mises à jour, À propos et Quitter.

## Écrire une note

- ⌥⌘N crée une note depuis n'importe quelle appli.
- Une note neuve s'ouvre en saisie. Une note qui a du texte s'ouvre en rendu : cliquez dedans, ou sur le crayon, pour la modifier. L'œil revient au rendu.
- La barre de titre déplace la note, les bords la redimensionnent, un double-clic sur le titre la renomme.
- La croix ferme la fenêtre et garde la note. Une note restée vide est supprimée.

![Une note de courses](img/note-fr.png)

En saisie, le bouton « Aa » (au survol) ouvre la barre de mise en forme. Le texte reste du Markdown : titres, gras, italique, souligné, barré, code, citations, listes, cases à cocher, liens et tableaux. Un clic coche une case ou ouvre un lien (⌥-clic pour placer le curseur dans le lien). Retour continue une liste.

![La saisie avec la barre de mise en forme](img/edition-fr.png)

## Commandes « / »

Tapez « / » en début de ligne ou après une espace, puis validez avec Retour ou Tab. Les commandes : liste, puces, numéros, titre, citation, tableau, séparateur, code, date, heure, lien, rappel, flotter, coller, bureaux, couleur, archiver, supprimer, fermer, nouvelle, bibliothèque, réglages.

## Options d'une note

Le bouton « ⋯ » règle la couleur et la police, fait flotter la note au-dessus des fenêtres, la colle au bureau, l'affiche sur tous les bureaux, l'archive ou la supprime (annulable pendant 10 secondes).

## Piles

Lâchez la barre de titre d'une note sur une autre : elles s'empilent et se déplacent ensemble. Cliquez sur une barre pour ouvrir la note. Le menu « ⋯ » propose les couleurs en spectre, uniques ou identiques, et permet de sortir une note, défaire ou fermer la pile. L'empilement automatique se désactive dans les réglages.

![Une pile de trois notes](img/pile-fr.png)

## Fan et Peek

**Fan** (⌥F) étale les notes actives en éventail. Feuilletez avec les flèches ou le pavé, ouvrez avec Retour ou un clic, fermez avec Échap. Taper du texte crée une note.

**Peek** (⌥`, affiché ⌥< sur un clavier français) fait passer la dernière note au-dessus de tout. Une seconde pression la range.

![Le Fan](img/fan-fr.png)

## Smart Calc

```
prix = 129€
remise = 27%
prix soldé = prix - remise
```

Le résultat (`94.17 €`) apparaît à droite de la ligne pendant la saisie, sans modifier le texte. `567+45 =` suivi de Retour inscrit le résultat dans la note. Sont reconnus : + − * / (ou × ÷ x), les parenthèses, les pourcentages et les symboles $ £ €.

![Smart Calc](img/calc-fr.png)

## Rappels

En début de ligne, écrivez `rappelle-moi demain à 20h de passer à la poste`, puis Retour. La ligne devient « 🔔 demain · 20:00 · passer à la poste ».

- Heures : `à 20h`, `à 8:15`. Une heure déjà passée vaut pour le lendemain.
- Délais : `dans 10 min`, `dans 2 heures`, `dans 3 jours`.
- Jours : `aujourd'hui`, `demain`, `vendredi`. Sans heure, 9 h.
- Anglais (`remind me`), espagnol (`recuérdame`) et italien (`ricordami`) sont aussi compris.

À l'heure dite, un son retentit, la note s'ouvre et 🔔 devient ✅. mSTICK doit être en marche. Effacer la ligne annule le rappel.

## Bibliothèque

⌥⌘L, ou relancez mSTICK depuis le Finder. On y cherche dans les titres et les textes, avec les filtres Toutes, Actives et Archivées. ⌘-clic et ⇧-clic sélectionnent plusieurs notes, un double-clic ouvre la note.

![La bibliothèque](img/bibliotheque-fr.png)

**Exporter** propose Markdown, texte brut, fichier unique ou archive `.stickies`. Sans sélection, toutes les notes listées sont exportées. **Importer** relit une archive `.stickies`. **Supprimer** demande confirmation, puis laisse 10 secondes pour annuler.

## Données, synchronisation et confidentialité

Les notes sont chiffrées en AES-GCM dans `~/Library/Application Support/mSTICK`, avec une clé rangée dans le Trousseau de ce Mac. Il n'y a ni compte, ni serveur, ni télémétrie.

Deux options se règlent dans l'onglet Données :

- la synchronisation entre Mac par un dossier (iCloud Drive par défaut), un fichier `.hmnote` par note, la version la plus récente gagne ;
- la copie de chaque note en `.md` dans un dossier, par exemple un coffre Obsidian. Seuls les fichiers créés par mSTICK sont modifiés.

Les fichiers de synchronisation, les copies Markdown et les exports ne sont pas chiffrés.

![L'onglet Données](img/donnees-fr.png)

## Réglages

Thème sombre, clair ou automatique ; police et taille des notes ; couleurs personnalisées ; police très lisible ; texte jusqu'à 150 % et interface de 90 à 150 % (⌥+, ⌥−, ⌥0 hors saisie) ; 8 croix de fermeture, à gauche ou à droite ; Auto Stack, Smart Calc, commandes « / » et rappels ; affichage sur les applis en plein écran ; icône de la barre des menus ; démarrage à l'ouverture de session. L'onglet Mises à jour règle la recherche quotidienne sur GitHub. Case cochée, la nouvelle version s'installe toute seule quand mSTICK n'est pas au premier plan, puis l'appli se relance sans prendre le focus ; si vous êtes en train de vous en servir, elle vous est proposée dans une fenêtre.

![Les réglages](img/reglages-fr.png)

## Raccourcis

| Partout | Action |
| --- | --- |
| ⌥⌘N | Nouvelle note |
| ⌥F | Fan |
| ⌥` | Peek |
| ⌥⌘L | Bibliothèque |
| ⌃⌥⌘H | Masquer ou montrer toutes les notes |

| Dans une note | Action |
| --- | --- |
| Échap (en saisie) | Fermer |
| ⌘W | Fermer |
| ⌘N | Nouvelle note |
| ⌘], ⌘[ (⌘$, ⌘^ sur clavier français) | Note active suivante, précédente (ouverte au besoin) |
| ⌘B, ⌘I, ⌘U | Gras, italique, souligné |
| ⌘F | Chercher dans la note |
| ⌘. | Couleur suivante |
| ⌘, | Réglages |
| ⇧⌘⌫ | Supprimer |

Les raccourcis globaux se changent dans l'onglet Clavier et ne demandent pas l'autorisation d'accessibilité.

![L'onglet Clavier](img/clavier-fr.png)

## Limites

Pas d'image dans les notes, pas de rappels récurrents, pas de dossiers, pas de verrouillage Touch ID.

## Licence

Licence MIT, © 2026 Starbudweiser. Fournie telle quelle, sans garantie. mSTICK fait partie du DESKTOP MAC TOOLKIT et s'inspire de Hold My Notes, sans lien avec ses auteurs.
