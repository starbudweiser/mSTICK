"""mSTICK, document « Guide d'utilisation » (FR | EN)."""
from socle_pdf import *


def side(name, fr, en, width="62mm"):
    """Comme shot_side, sans le cadre noir : les captures ont déjà leurs coins arrondis."""
    def one(l, t): return f'<div class="side"><img style="display:block;flex:none;width:{width}" src="../img/{name}-{l}.png"><div style="flex:1">{t}</div></div>'
    return bi2(one("fr", fr), one("en", en))


d = Doc("guide", ("Guide d'utilisation", "User Guide"), "cover-guide.jpg")
d.cover(("Écrire, empiler, calculer, se faire rappeler, retrouver et sauvegarder ses notes.",
         "Write, stack, calculate, get reminded, find and back up your notes."))
d.toc(art="toc-guide.jpg")

# 1 -------------------------------------------------------------------------------------------------------------------------------
d.opener("1", ("Les notes", "Notes"),
         ("Créer, lire, modifier, habiller et fermer une note.",
          "Create, read, edit, style and close a note."),
         "notes.jpg", ("Notes", "Notes"))

d.add(title(("Notes", "Notes"), ("Lire et écrire", "Read and write")) +
      side("note",
                "<p>Une note avec du texte s'ouvre en <b>rendu</b>, sans les balises. Cliquez dans le texte, ou sur le crayon au survol, pour le modifier ; l'œil revient au rendu.</p><p>Une note neuve s'ouvre directement en saisie. Glissez la barre de titre pour la déplacer, les bords pour la redimensionner, double-cliquez le titre pour la renommer.</p><p>La croix ferme la fenêtre sans effacer la note. Une note restée vide est supprimée à la fermeture.</p>",
                "<p>A note with text opens as a <b>preview</b>, without the markup. Click the text, or the pencil that appears on hover, to edit it; the eye goes back to the preview.</p><p>A new note opens ready for typing. Drag the title bar to move it, drag the edges to resize it, double-click the title to rename it.</p><p>The close button closes the window and keeps the note. A note left empty is deleted when you close it.</p>", "50mm") +
      h3(("Dans la saisie", "While editing")) +
      bullets([("Cliquez sur une case à cocher pour la cocher ; cliquez sur un lien pour l'ouvrir (⌥-clic pour y placer le curseur).", "Click a checkbox to tick it; click a link to open it (⌥-click to put the cursor in it)."),
               ("Retour continue une liste ; une puce vide la termine. Le collage se fait en texte brut.", "Return continues a list; an empty item ends it. Paste inserts plain text.")]),
      ("Notes", "Notes"))

d.add(title(("Mise en forme", "Formatting"), ("Barre, Markdown et « / »", "Toolbar, Markdown and “/”")) +
      side("edition",
                "<p>Au survol, en saisie, le bouton <b>Aa</b> déplie la barre : gras, italique, souligné, barré, titre, puces, numéros, cases et lien.</p><p>Le texte reste du Markdown : titres (#), gras, italique, code, citations, tableaux.</p>",
                "<p>While editing, hover the note and press <b>Aa</b> to open the toolbar: bold, italic, underline, strikethrough, heading, bullets, numbers, checklist and link.</p><p>The text stays plain Markdown: headings (#), bold, italic, code, quotes, tables.</p>", "54mm") +
      h3(("Commandes « / »", "“/” commands")) +
      text("En début de ligne ou après une espace, tapez « / », puis validez avec Retour ou Tab : liste, puces, numéros, titre, citation, tableau, séparateur, code, date, heure, lien, rappel, flotter, coller, bureaux, couleur, archiver, supprimer, fermer, nouvelle, bibliothèque, réglages.",
           "At the start of a line or after a space, type “/”, then confirm with Return or Tab: checklist, bullets, numbers, heading, quote, table, divider, code, date, time, link, reminder, float, glue, desktops, color, archive, delete, close, new, library, settings."),
      ("Mise en forme", "Formatting"))

d.add(title(("Options", "Options"), ("Le menu « ⋯ » d'une note", "The “⋯” menu of a note")) +
      table((["Option", "Effet"], ["Option", "Effect"]),
            [(["Couleur", "7 couleurs de base, plus les vôtres ajoutées dans les réglages"], ["Color", "7 built-in colors, plus your own added in Settings"]),
             (["Police", "police du système ou une police propre à la note"], ["Font", "system font or a font for that note"]),
             (["Flotter au-dessus des fenêtres", "la note reste devant"], ["Float on top", "the note stays in front"]),
             (["Coller au bureau", "la note reste derrière les fenêtres des autres applis"], ["Glue to desktop", "the note stays behind other apps' windows"]),
             (["Sur tous les bureaux", "la note vous suit d'un bureau à l'autre"], ["Show on all desktops", "the note follows you from desktop to desktop"]),
             (["Archiver", "la note est fermée et rangée dans la bibliothèque"], ["Archive", "the note is closed and kept in the library"]),
             (["Supprimer la note", "annulable pendant 10 secondes"], ["Delete note", "can be undone for 10 seconds"])]),
      ("Options", "Options"))

# 2 -------------------------------------------------------------------------------------------------------------------------------
d.opener("2", ("Piles, Fan et Peek", "Stacks, Fan and Peek"),
         ("Trois façons de garder beaucoup de notes sans encombrer l'écran.",
          "Three ways to keep many notes without cluttering the screen."),
         "stack.jpg", ("Piles", "Stacks"), right=True)

d.add(title(("Piles", "Stacks"), ("Auto Stack", "Auto Stack")) +
      side("pile",
                "<p>Glissez une note et lâchez sa barre de titre sur une autre : elles forment une pile qui se déplace d'un bloc.</p><p>Cliquez sur une barre pour ouvrir cette note.</p><p>Menu « ⋯ », rubrique Pile : couleurs en <b>spectre</b>, <b>uniques</b> ou <b>identiques</b>, <b>Sortir de la pile</b>, <b>Défaire la pile</b>, <b>Fermer la pile</b>.</p><p>L'empilement automatique se désactive dans les réglages.</p>",
                "<p>Drag a note and drop its title bar onto another one: they become a stack that moves as one block.</p><p>Click a bar to open that note.</p><p>In the “⋯” menu, under Stack: <b>Spectrum</b>, <b>Unique</b> or <b>Same</b> colors, <b>Remove from stack</b>, <b>Unstack notes</b>, <b>Close stack</b>.</p><p>Auto Stack can be turned off in Settings.</p>", "56mm"),
      ("Piles", "Stacks"))

d.add(title(("Feuilleter", "Flip through"), ("Fan et Peek", "Fan and Peek")) +
      bi('<figure><img style="display:block;width:92%" src="../img/fan-fr.png"><figcaption>Le Fan : les notes actives en éventail, la plus récemment modifiée devant.</figcaption></figure>',
         '<figure><img style="display:block;width:92%" src="../img/fan-en.png"><figcaption>The Fan: your active notes spread like cards, the most recently edited one in front.</figcaption></figure>') +
      table((["Touche ou geste", "Action"], ["Key or gesture", "Action"]),
            [(["⌥F", "ouvrir ou fermer le Fan"], ["⌥F", "open or close the Fan"]),
             (["Flèches, défilement au pavé", "feuilleter"], ["Arrows, trackpad scroll", "flip through"]),
             (["Retour ou clic", "ouvrir la carte de devant"], ["Return or click", "open the front card"]),
             (["Taper du texte", "créer une note qui commence par ce texte"], ["Type text", "create a note starting with that text"]),
             (["⌥` (⌥< sur clavier français)", "Peek : la dernière note passe devant tout ; une seconde pression la range"], ["⌥` (⌥< on a French keyboard)", "Peek: the last note comes above everything; press again to put it away"])]),
      ("Feuilleter", "Flip through"))

# 3 -------------------------------------------------------------------------------------------------------------------------------
d.opener("3", ("Smart Calc et rappels", "Smart Calc and reminders"),
         ("Des calculs et des échéances écrits en toutes lettres dans la note.",
          "Sums and due times written as ordinary lines in the note."),
         "smart.jpg", ("Calculs et rappels", "Sums and reminders"))

d.add(title(("Smart Calc", "Smart Calc"), ("Calculs et valeurs nommées", "Sums and named values")) +
      side("calc",
                "<p>Écrivez <code>prix = 129€</code>, <code>remise = 27%</code>, puis <code>prix soldé = prix - remise</code> : le résultat s'affiche à droite, sans modifier votre texte.</p><p>Tapez <code>567+45 =</code> puis Retour : le résultat s'inscrit dans la note.</p>",
                "<p>Write <code>price = $129</code>, <code>discount = 27%</code>, then <code>sale price = price - discount</code>: the result appears on the right and your text is not changed.</p><p>Type <code>567+45 =</code> then Return: the result is written into the note.</p>", "56mm") +
      bullets([("Opérations + − * / (ou × ÷ x), parenthèses, pourcentages, symboles $ £ €.", "Operators + − * / (or × ÷ x), parentheses, percentages, $ £ € symbols."),
               ("Les résultats en filigrane se voient pendant la saisie.", "The inline results show while you edit.")]),
      ("Smart Calc", "Smart Calc"))

d.add(title(("Rappels", "Reminders"), ("« rappelle-moi »", "“remind me”")) +
      text("En début de ligne, écrivez par exemple <code>rappelle-moi demain à 20h de passer à la poste</code>, puis Retour. La ligne devient « 🔔 demain · 20:00 · passer à la poste ».",
           "At the start of a line, write for example <code>remind me tomorrow at 8pm to pick up lunch</code>, then Return. The line becomes “🔔 tomorrow · 8:00 PM · pick up lunch”.", tags=True) +
      table((["Vous écrivez", "Compris comme"], ["You write", "Read as"]),
            [(["à 20h, à 8:15", "cette heure ; demain si elle est passée"], ["at 8pm, at 8:15", "that time; tomorrow if it has passed"]),
             (["dans 10 min, dans 2 heures, dans 3 jours", "un délai à partir de maintenant"], ["in 10 min, in 2 hours, in 3 days", "a delay from now"]),
             (["aujourd'hui, demain, vendredi", "le jour ; 9 h si aucune heure n'est donnée"], ["today, tomorrow, Friday", "the day; 9 am when no time is given"])]) +
      bullets([("À l'heure dite, un son retentit, la note s'ouvre et 🔔 devient ✅.", "When it is due, a sound plays, the note opens and 🔔 becomes ✅."),
               ("mSTICK doit être en marche. Effacer la ligne annule le rappel.", "mSTICK must be running. Deleting the line cancels the reminder."),
               ("Déclencheurs en français, anglais, espagnol (recuérdame) et italien (ricordami).", "Trigger words in French, English, Spanish (recuérdame) and Italian (ricordami).")]),
      ("Rappels", "Reminders"))

# 4 -------------------------------------------------------------------------------------------------------------------------------
d.opener("4", ("Bibliothèque et données", "Library and data"),
         ("Chercher, exporter, synchroniser, et ce qui est chiffré.",
          "Search, export, sync, and what is encrypted."),
         "safe.jpg", ("Données", "Data"), right=True)

d.add(title(("Bibliothèque", "Library"), ("Toutes les notes (⌥⌘L)", "All notes (⌥⌘L)")) +
      shot("bibliotheque", ("Liste filtrable à gauche, aperçu de la note choisie à droite.", "Filterable list on the left, preview of the selected note on the right.")) +
      bullets([("Recherche dans les titres et les textes ; filtres Toutes, Actives, Archivées.", "Search titles and text; All, Active and Archived filters."),
               ("Double-clic ou « Ouvrir » affiche la note sur le bureau ; ⌘-clic et ⇧-clic sélectionnent plusieurs notes.", "Double-click or Open puts the note on the desktop; ⌘-click and ⇧-click select several notes."),
               ("Supprimer demande confirmation, puis laisse 10 secondes pour annuler.", "Delete asks for confirmation, then gives you 10 seconds to undo.")]),
      ("Bibliothèque", "Library"))

d.add(title(("Sauvegarde", "Backup"), ("Export, synchro, chiffrement", "Export, sync, encryption")) +
      side("donnees",
                "<p><b>Exporter</b> (bibliothèque) : Markdown, texte brut, fichier unique ou archive <code>.stickies</code>. Sans sélection, toutes les notes listées partent. <b>Importer</b> relit une archive <code>.stickies</code>.</p><p><b>Synchroniser</b> : un fichier <code>.hmnote</code> par note dans un dossier partagé ; la version la plus récente gagne.</p><p><b>Dossier Markdown</b> : une copie <code>.md</code> de chaque note, par exemple dans un coffre Obsidian.</p>",
                "<p><b>Export</b> (library): Markdown, plain text, a single file or a <code>.stickies</code> archive. With nothing selected, every listed note is exported. <b>Import</b> reads a <code>.stickies</code> archive back.</p><p><b>Sync</b>: one <code>.hmnote</code> file per note in a shared folder; the newest version wins.</p><p><b>Markdown folder</b>: a <code>.md</code> copy of each note, for example in an Obsidian vault.</p>", "52mm") +
      note(("La clé de chiffrement reste dans le Trousseau de ce Mac. Les fichiers de synchronisation, les copies Markdown et les exports ne sont pas chiffrés.",
            "The encryption key stays in this Mac's Keychain. Sync files, Markdown copies and exports are not encrypted.")),
      ("Sauvegarde", "Backup"))

# 5 -------------------------------------------------------------------------------------------------------------------------------
d.opener("5", ("Réglages et raccourcis", "Settings and shortcuts"),
         ("Adapter l'apparence, la lecture et le clavier.",
          "Adjust the look, the reading comfort and the keyboard."),
         "fan.jpg", ("Réglages", "Settings"))

d.add(title(("Réglages", "Settings"), ("Général", "General")) +
      side("reglages",
                "<p><b>Apparence</b> : thème sombre, clair ou automatique, police, taille de 10 à 24 pt, couleurs personnalisées.</p><p><b>Lecture</b> : police très lisible, texte jusqu'à 150 %, interface de 90 à 150 % (⌥+, ⌥−, ⌥0 hors saisie).</p><p>Plus bas : 8 croix de fermeture, à gauche ou à droite, Auto Stack, Smart Calc, commandes « / », rappels, plein écran, icône de la barre des menus, démarrage à l'ouverture de session.</p>",
                "<p><b>Appearance</b>: dark, light or automatic theme, font, size from 10 to 24 pt, custom colors.</p><p><b>Reading</b>: highly legible font, text up to 150%, interface from 90 to 150% (⌥+, ⌥−, ⌥0 outside text).</p><p>Further down: 8 close button styles, left or right, Auto Stack, Smart Calc, “/” commands, reminders, full screen, menu bar icon, start at login.</p>", "56mm") +
      note(("Si vous masquez l'icône de la barre des menus, relancez mSTICK depuis le Finder pour ouvrir la bibliothèque. L'onglet « Mises à jour » règle la recherche quotidienne : case cochée, la nouvelle version s'installe quand mSTICK n'est pas au premier plan, avec relance sans prise de focus ; sinon elle est proposée.",
            "If you hide the menu bar icon, open mSTICK again from Finder to get the library. The Updates tab controls the daily check: with the box ticked, a new version installs when mSTICK is not in the foreground and relaunches without taking focus; otherwise it is offered.")),
      ("Réglages", "Settings"))

d.add(title(("Clavier", "Keyboard"), ("Les raccourcis", "Shortcuts")) +
      table((["Partout", "Action"], ["Anywhere", "Action"]),
            [(["⌥⌘N", "nouvelle note"], ["⌥⌘N", "new note"]),
             (["⌥F", "Fan"], ["⌥F", "Fan"]),
             (["⌥`", "Peek"], ["⌥`", "Peek"]),
             (["⌥⌘L", "bibliothèque"], ["⌥⌘L", "library"]),
             (["⌃⌥⌘H", "masquer ou montrer toutes les notes"], ["⌃⌥⌘H", "hide or show all notes"])]) +
      table((["Dans une note", "Action"], ["In a note", "Action"]),
            [(["Échap", "fermer (pendant la saisie)"], ["Esc", "close (while editing)"]),
             (["⌘W, ⌘N", "fermer, nouvelle note"], ["⌘W, ⌘N", "close, new note"]),
             (["⌘], ⌘[ (⌘$, ⌘^ en AZERTY)", "note active suivante, précédente"], ["⌘], ⌘[ (⌘$, ⌘^ on AZERTY)", "next, previous active note"]),
             (["⌘B, ⌘I, ⌘U", "gras, italique, souligné"], ["⌘B, ⌘I, ⌘U", "bold, italic, underline"]),
             (["⌘F", "chercher dans la note"], ["⌘F", "find in the note"]),
             (["⌘.", "couleur suivante"], ["⌘.", "next color"]),
             (["⌘,", "réglages"], ["⌘,", "settings"]),
             (["⇧⌘⌫", "supprimer la note"], ["⇧⌘⌫", "delete the note"])]) +
      text("Les cinq raccourcis globaux se changent dans Réglages, onglet Clavier. Ils ne demandent pas l'autorisation d'accessibilité.",
           "The five global shortcuts can be changed in Settings, Keyboard tab. They need no Accessibility permission."),
      ("Clavier", "Keyboard"))
