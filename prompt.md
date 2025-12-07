Erstelle ein Python-Programm 'leistungsfach_wahl.py', das die Datei pflichtbereich.csv einliest und alle Fächerkombinationen (die Reihenfolge spielt keine Rolle) aus drei Leistungsfächern generiert als Tupel, z.B: 

(Englisch, Deutsch, Mathe)

Jetzt sollen nur die Kombinationen ausgegeben werden, die den folgenden Regeln entsprechen:
Zwei der drei Leistungsfächer sind die Fächer Deutsch, Mathematik, eine Fremdsprache oder eine Naturwissenschaft.

Kannst du den Dialog in abiwahl_dialog.py so mit streamlit implementieren, dass der Benutzer durch selektionboxen die drei Leistungsfächer auswählen kann. Erstelle dazu eine Datei 'abiwahl.py' 

Nein - ich möchte dieselbe Logik wie in 'abiwahl_dialog.py'. Die Fächer sollen noch nicht benannt werden, sondern nur ihre Kategorie. Es gibt D,M,FS,NW,GE,KMS. Wenn als erstes NW ausgewählt wird, stehen für die 2. Wahl nur noch bestimmte andere Kategorien zur Auswahl (das ist in abiwahl_dialog.py so implementiert). Genau diese Logik möchte ich auch in 'abiwahl.py' mit streamlit. Wenn die drei Leistungfächer ausgewählt sind, zeigen die zwei letzten Einträge (wm) welche mündlichen Fächer möglich sind, wobei '-' für freie Auswahl steht.