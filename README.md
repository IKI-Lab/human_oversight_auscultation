# Struktur des Projektes
## Das Wichtigste für den Experiment-Leiter/in:
**./files/** - Alle Ausgabendateien werden hier gespeichert. Der Ordner wird von GIT nicht getrackt. D.h. die Ausgabendateien sind nur auf dem Rechner gespeichert.

**./stimuli/** - alle Videos oder Audios, die gezeigt werden sollen, werden hier gespeichert.

**./txt/** - Der Ordner enthält alle Instruktionen 

**trials.csv** - die csv-Datei, die Fälle enthält. Z.B. Namen, IDs und Auskultationswerte im Fall der Auskultationsexperimenten.

**matrix.csv** - Zuordnungstabelle. Die Zeilen sind Probandennummer. Die Spaltennummer sind die Reihenfolge der IDs, die in trials.csv definiert sind. Z.B. die Zeile 17 und die Spalte 1 mit dem Wert 25 bedeutet, dass dem 17ten Proband wird den Fall 25 aus trials.csv als erstes angezeigt. 

**namen.csv** - (optional)  fake names, die für Vignetten aus trials.csv generiert wurden.

## Code
**.gitignore** - alle Dateien, die von Git-Tracking ausgeschlossen wurden.

**ptext.py** - eine Bibliothek, die die Arbeit mit den Texten in pygame leichter macht.
Please see [README.md](https://github.com/cosmologicon/pygame-text) for explanation of options.

**main.py** - hier definiert man den Durchlauf des Experimentes.

**experimentGUI.py** - Hier werden anhand von `Tools.py` erstellten Screen-Templates mit Daten gefüllt. Z.B. `instruct()` ruft `Tools.screen_with_text()` auf und befüllt das mit dem Text aus der Textdatei in 'txt/instructions_intro'. 

**Tools.py** - hier werden funktionen, die Screen-Templates erzeugen. Z.B. `screen_with_image(image: str)` nimmt ein Pfad zu einem Bild und gibt ein Screen mit dem Bild darauf.