"""mSTICK, document « Présentation » (FR | EN)."""
from socle_pdf import *

d = Doc("presentation", ("Présentation", "Overview"), "cover-presentation.jpg")
d.cover(("Des notes posées sur le bureau du Mac, empilables, chiffrées sur le disque et rappelées d'une touche.",
         "Notes that sit on your Mac desktop, stack together, stay encrypted on disk and come back with one key."))
d.toc(art="toc-presentation.jpg")

# 1 -------------------------------------------------------------------------------------------------------------------------------
d.opener("1", ("Pourquoi mSTICK", "Why mSTICK"),
         ("Un numéro à recopier, trois courses, un calcul : ces bouts de texte doivent rester sous les yeux sans ouvrir une grosse appli.",
          "A number to copy, three errands, a quick sum: these scraps need to stay in sight without opening a large app."),
         "why.jpg", ("Présentation", "Overview"))

d.add(title(("Présentation", "Overview"), ("Ce que fait mSTICK", "What mSTICK does")) +
      cards([("De vraies fenêtres", "Chaque note est une fenêtre posée où vous voulez. Elle peut flotter au-dessus des autres, rester collée au bureau ou suivre sur tous les bureaux.",
              "Real windows", "Each note is a window you put where you like. It can float above others, stay glued to the desktop or follow you across desktops."),
             ("Markdown et calculs", "Titres, cases à cocher, tableaux et liens sont mis en forme. Smart Calc affiche le résultat de vos calculs à côté de la ligne.",
              "Markdown and sums", "Headings, checkboxes, tables and links are formatted. Smart Calc shows the result of your sums beside the line."),
             ("Piles, Fan et Peek", "Empilez des notes, feuilletez-les comme des cartes avec ⌥F, ou sortez la dernière avec un seul raccourci.",
              "Stacks, Fan and Peek", "Stack notes, flip through them like cards with ⌥F, or pull up the last one with a single shortcut."),
             ("Chiffré, sans compte", "Les notes sont chiffrées en AES-GCM sur le Mac. Aucun compte, aucun serveur, aucune télémétrie.",
              "Encrypted, no account", "Notes are encrypted with AES-GCM on your Mac. No account, no server, no telemetry.")]),
      ("Présentation", "Overview"))

d.add(title(("Aperçu", "At work"), ("Une note et une pile", "A note and a stack")) +
      bi('<div style="display:flex;gap:5mm;align-items:flex-start"><div style="width:60mm"><img style="width:100%" src="../img/note-fr.png"></div><div style="width:60mm"><img style="width:100%" src="../img/pile-fr.png"></div></div>',
         '<div style="display:flex;gap:5mm;align-items:flex-start"><div style="width:60mm"><img style="width:100%" src="../img/note-en.png"></div><div style="width:60mm"><img style="width:100%" src="../img/pile-en.png"></div></div>') +
      text("À gauche, une note de courses avec cases à cocher et tableau. À droite, trois notes empilées : deux barres de titre et la note ouverte dessous.",
           "On the left, a shopping note with checkboxes and a table. On the right, three stacked notes: two title bars with the open note below."),
      ("Aperçu", "At work"))

# 2 -------------------------------------------------------------------------------------------------------------------------------
d.opener("2", ("Comment ça marche", "How it works"),
         ("Une icône dans la barre des menus, des raccourcis globaux et des notes qui reviennent à leur place.",
          "A menu bar icon, global shortcuts and notes that come back where you left them."),
         "notes.jpg", ("Fonctionnement", "How it works"), right=True)

d.add(title(("Fonctionnement", "How it works"), ("En quatre étapes", "In four steps")) +
      steps([("<b>Créer une note.</b> ⌥⌘N depuis n'importe quelle appli, ou « Nouvelle note » dans le menu de la barre.",
              "<b>Create a note.</b> ⌥⌘N from any app, or New note in the menu bar menu."),
             ("<b>Écrire.</b> Tapez du Markdown, ou tapez « / » pour choisir une liste, un tableau, la date ou un rappel.",
              "<b>Write.</b> Type Markdown, or type “/” to pick a checklist, a table, the date or a reminder."),
             ("<b>Ranger.</b> Déposez une note sur une autre pour les empiler, ou archivez celle qui ne sert plus.",
              "<b>Tidy up.</b> Drop one note onto another to stack them, or archive the one you no longer need."),
             ("<b>Retrouver.</b> Fan (⌥F) pour feuilleter, Bibliothèque (⌥⌘L) pour chercher dans tous les titres et textes.",
              "<b>Find again.</b> Fan (⌥F) to flip through, Library (⌥⌘L) to search every title and text.")]) +
      bi('<div style="width:104mm;margin-top:4px"><img style="width:100%" src="../img/fan-fr.png"></div>', '<div style="width:104mm;margin-top:4px"><img style="width:100%" src="../img/fan-en.png"></div>'),
      ("Fonctionnement", "How it works"))

# 3 -------------------------------------------------------------------------------------------------------------------------------
d.opener("3", ("En bref", "At a glance"),
         ("La fiche technique et les limites connues.",
          "Technical facts and known limits."),
         "safe.jpg", ("En bref", "At a glance"))

d.add(title(("En bref", "At a glance"), ("Fiche technique", "Facts and limits")) +
      table((["Sujet", "Détail"], ["Topic", "Detail"]),
            [(["Version", "1.1.5, licence MIT"], ["Version", "1.1.5, MIT license"]),
             (["Système", "macOS 14 ou plus, Apple Silicon"], ["System", "macOS 14 or later, Apple Silicon"]),
             (["Langues", "français, anglais, espagnol, italien"], ["Languages", "French, English, Spanish, Italian"]),
             (["Stockage", "un fichier chiffré par note, clé dans le Trousseau"], ["Storage", "one encrypted file per note, key in the Keychain"]),
             (["Synchronisation", "facultative, par un dossier (iCloud Drive par défaut), fichiers en clair"], ["Sync", "optional, through a folder (iCloud Drive by default), files not encrypted"]),
             (["Réseau", "recherche des mises à jour sur GitHub"], ["Network", "update checks on GitHub"])]) +
      h3(("Ce que mSTICK ne fait pas", "What mSTICK does not do")) +
      bullets([("Pas d'image dans les notes.", "No images inside notes."),
               ("Pas de rappels récurrents.", "No recurring reminders."),
               ("Pas de dossiers ni de verrouillage par Touch ID.", "No folders and no Touch ID lock.")]),
      ("En bref", "At a glance"))

d.chapter("4", ("Licence et soutien", "License and support"))
d.add(title(("Licence et soutien", "License and support"), ("Libre et gratuit", "Free and open source")) +
      identity("mSTICK fait partie du DESKTOP MAC TOOLKIT.", "mSTICK is part of the DESKTOP MAC TOOLKIT.") +
      text("mSTICK est publié sous <b>licence MIT</b>, fourni tel quel et sans garantie. Le code source est sur <b>github.com/starbudweiser/mSTICK</b>. L'appli s'inspire de Hold My Notes, sans lien avec ses auteurs.",
           "mSTICK is released under the <b>MIT license</b>, provided as is and without warranty. The source code is at <b>github.com/starbudweiser/mSTICK</b>. The app is inspired by Hold My Notes and is not affiliated with its authors.", tags=True) +
      note(("<b>♥ Soutenir le projet</b> : facultatif, aucune fonction n'est bloquée. Lien dans « À propos » : github.com/sponsors/starbudweiser.",
            "<b>♥ Support the project</b>: optional, no feature is locked. Link in About: github.com/sponsors/starbudweiser.")) +
      stats([("4", ("langues", "languages")), ("8", ("croix de fermeture", "close button styles")), ("7", ("couleurs de base", "built-in colors")), ("1.1.5", ("version décrite ici", "version described here"))]),
      ("Licence", "License"))
