import csv
wahlen = []
reihenfolge = ['D','M','FS','NW','GE','KMS','-']
f = open('abiwahl_input.csv', 'r', encoding='utf-8')
for line in f:
    line = line.strip()
    if len(line)==0: continue
    if line.startswith('s1'): continue

    zeile = line.split(',')
    ws = sorted(zeile[0:3],key=reihenfolge.index)  # drei schriftliche Fächer
    wm = sorted(zeile[3:5],key=reihenfolge.index)  # zwei mündliche Fächer

    if (ws,wm) not in wahlen:
        wahlen.append((ws,wm))
f.close()

s1 = input('Bitte erstes Leistungsfach eingeben: ')
s2set = set()
for ws,_ in wahlen:
    if s1 in ws:
        for s2 in ws:
            if s2 != s1:
                s2set.add(s2)
s2list = sorted(list(s2set), key=reihenfolge.index)
print('Mögliche zweite Leistungsfächer:')
print(s2list)
s2 = input('Bitte zweites Leistungsfach eingeben: ')
s3set = set()
for ws,_ in wahlen:
    if s1 in ws and s2 in ws:
        for s3 in ws:
            if s3 != s1 and s3 != s2:
                s3set.add(s3)
s3list = sorted(list(s3set), key=reihenfolge.index)
print('Mögliche dritte Leistungsfächer:')
print(s3list)
s3 = input('Bitte drittes Leistungsfach eingeben: ')
print('Abiturprüfung:')
for ws,wm in wahlen:
    if s1 in ws and s2 in ws and s3 in ws:
        print(ws,wm)