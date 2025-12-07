import csv
from itertools import combinations

# CSV-Datei einlesen
faecher = []
with open('pflichtbereich.csv', 'r', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    for row in reader:
        faecher.append(row['fach'].strip())

# Kategorien definieren
fremdsprachen = {'Englisch', 'Französisch', 'Spanisch'}
naturwissenschaften = {'Biologie', 'Chemie', 'Physik'}
kernfaecher = {'Deutsch', 'Mathematik'}

# Alle Fächer, die zu den Kernfächern, Fremdsprachen oder Naturwissenschaften gehören
relevante_faecher = kernfaecher | fremdsprachen | naturwissenschaften

# Funktion zum Prüfen der Regel
def erfuellt_regel(kombination):
    """
    Prüft, ob mindestens zwei der drei Leistungsfächer 
    Deutsch, Mathematik, eine Fremdsprache oder eine Naturwissenschaft sind.
    """
    anzahl_relevante = sum(1 for fach in kombination if fach in relevante_faecher)
    return anzahl_relevante >= 2

# Alle Kombinationen aus drei Leistungsfächern generieren
alle_kombinationen = list(combinations(faecher, 3))

# Nur Kombinationen filtern, die die Regel erfüllen
gueltige_kombinationen = [k for k in alle_kombinationen if erfuellt_regel(k)]

# Ausgabe der Kombinationen
print(f"Anzahl gültiger Kombinationen: {len(gueltige_kombinationen)}")
for kombination in gueltige_kombinationen:
    print(kombination)
