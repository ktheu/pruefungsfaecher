import streamlit as st
import csv

# Seitenkonfiguration
st.set_page_config(page_title="Abitur-Wahl (Baden-Württemberg)", page_icon="🎓")

# Titel
st.title("🎓 Abiturprüfungs-Wahl (Baden-Württemberg)")
st.markdown("---")

# Wahlen aus CSV einlesen
@st.cache_data
def lade_wahlen():
    wahlen = []
    reihenfolge = ['D', 'M', 'FS', 'NW', 'GE', 'KMS', '-']
    
    with open('abiwahl_input.csv', 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if len(line) == 0:
                continue
            if line.startswith('s1'):
                continue
            
            zeile = line.split(',')
            ws = sorted(zeile[0:3], key=reihenfolge.index)  # drei schriftliche Fächer
            wm = sorted(zeile[3:5], key=reihenfolge.index)  # zwei mündliche Fächer
            
            if (ws, wm) not in wahlen:
                wahlen.append((ws, wm))
    
    return wahlen, reihenfolge

wahlen, reihenfolge = lade_wahlen()

# Kategorienamen für Anzeige
kategorie_namen = {
    'D': 'Deutsch',
    'M': 'Mathematik',
    'FS': 'Fremdsprache',
    'NW': 'Naturwissenschaft',
    'GE': 'Gesellschaftswissenschaft',
    'KMS': 'Kunst/Musik/Sport',
    '-': 'freie Wahl'
}

# Funktion: Mögliche zweite Leistungsfächer ermitteln
def get_s2_optionen(s1, wahlen, reihenfolge):
    s2set = set()
    for ws, _ in wahlen:
        if s1 in ws:
            for s2 in ws:
                if s2 != s1:
                    s2set.add(s2)
    return sorted(list(s2set), key=reihenfolge.index)

# Funktion: Mögliche dritte Leistungsfächer ermitteln
def get_s3_optionen(s1, s2, wahlen, reihenfolge):
    s3set = set()
    for ws, _ in wahlen:
        if s1 in ws and s2 in ws:
            for s3 in ws:
                if s3 != s1 and s3 != s2:
                    s3set.add(s3)
    return sorted(list(s3set), key=reihenfolge.index)

# Funktion: Mögliche mündliche Prüfungen ermitteln
def get_muendliche_pruefungen(s1, s2, s3, wahlen):
    ergebnisse = []
    for ws, wm in wahlen:
        if s1 in ws and s2 in ws and s3 in ws:
            ergebnisse.append((ws, wm))
    return ergebnisse

# Auswahl der Leistungsfächer
st.subheader("Wählen Sie Ihre drei schriftlichen Leistungsfächer:")

# Erste Auswahl
alle_kategorien = ['D', 'M', 'FS', 'NW', 'GE', 'KMS']
s1_optionen_display = ["---"] + [f"{k} ({kategorie_namen[k]})" for k in alle_kategorien]
s1_display = st.selectbox(
    "1. Leistungsfach (schriftlich)",
    options=s1_optionen_display,
    key="s1"
)

if s1_display != "---":
    s1 = s1_display.split()[0]  # Extrahiere die Abkürzung
    
    # Zweite Auswahl
    s2_optionen = get_s2_optionen(s1, wahlen, reihenfolge)
    s2_optionen_display = ["---"] + [f"{k} ({kategorie_namen[k]})" for k in s2_optionen]
    s2_display = st.selectbox(
        "2. Leistungsfach (schriftlich)",
        options=s2_optionen_display,
        key="s2"
    )
    
    if s2_display != "---":
        s2 = s2_display.split()[0]
        
        # Dritte Auswahl
        s3_optionen = get_s3_optionen(s1, s2, wahlen, reihenfolge)
        s3_optionen_display = ["---"] + [f"{k} ({kategorie_namen[k]})" for k in s3_optionen]
        s3_display = st.selectbox(
            "3. Leistungsfach (schriftlich)",
            options=s3_optionen_display,
            key="s3"
        )
        
        if s3_display != "---":
            s3 = s3_display.split()[0]
            
            # Mündliche Prüfungen ermitteln
            ergebnisse = get_muendliche_pruefungen(s1, s2, s3, wahlen)
            
            if ergebnisse:
                # Da es nur eine Möglichkeit gibt, nehmen wir die erste
                ws, wm = ergebnisse[0]
                
                st.markdown("---")
                st.subheader("✅ Ihre Abiturprüfung:")
                
                # Anzeige in gleichem Format wie die Leistungsfächer
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown("### 📝 Schriftliche Prüfungen:")
                    for i, fach in enumerate(ws, 1):
                        st.info(f"**{i}. Leistungsfach:** {fach} ({kategorie_namen[fach]})")
                
                with col2:
                    st.markdown("### 🗣️ Mündliche Prüfungen:")
                    for i, fach in enumerate(wm, 1):
                        if fach == '-':
                            st.success(f"**{i}. mündliches Fach:** {kategorie_namen[fach]}")
                        else:
                            st.success(f"**{i}. mündliches Fach:** {fach} ({kategorie_namen[fach]})")
            else:
                st.error("Keine gültige Kombination gefunden!")

# Zusätzliche Informationen in der Sidebar
with st.sidebar:
    st.header("ℹ️ Kategorien")
    st.markdown("""
    **D** = Deutsch  
    **M** = Mathematik  
    **FS** = Fremdsprache  
    **NW** = Naturwissenschaft  
    **GE** = Gesellschaftswissenschaft  
    **KMS** = Kunst/Musik/Sport     
                 
    ---
    
    ### Hinweise:
    - Wählen Sie nacheinander die drei schriftlichen Leistungsfächer
    - Die verfügbaren Optionen werden dynamisch angepasst
    - Nach der dritten Auswahl werden die mündlichen Prüfungsfächer angezeigt
    """)
