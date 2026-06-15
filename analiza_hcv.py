import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# 1. Učitavanje podataka
try:
    df = pd.read_csv('hcv_podaci.csv')
    print("✅ HCV podaci su uspešno učitani!")
    print(f"Uzorak sadrži podatke za {df.shape[0]} pacijenata.\n")
except FileNotFoundError:
    print("❌ Greška: 'hcv_podaci.csv' nije pronađen.")
    exit()

# 2. Čišćenje podataka - Provera i sređivanje praznih laboratorijskih nalaza
print("--- PROVERA NEDOSTAJUĆIH VREDNOSTI PO PARAMETRIMA ---")
prazna_polja = df.isnull().sum()
print(prazna_polja[prazna_polja > 0], "\n")

# Menjamo prazna polja medijanom te kolone kako ne bismo kvarili statistiku
for kolona in df.columns:
    if df[kolona].isnull().sum() > 0:
        df[kolona] = df[kolona].fillna(df[kolona].median())
print("✅ Sva prazna laboratorijska polja su uspešno popunjena medijanom.\n")

# Skraćujemo labele kategorija da grafikoni izgledaju čistije i profesionalnije
mapa_kategorija = {
    '0=Blood Donor': 'Zdravi',
    '0s=suspect Blood Donor': 'Sumnjivi',
    '1=Hepatitis': 'Hepatitis C',
    '2=Fibrosis': 'Fibroza',
    '3=Cirrhosis': 'Ciroza'
}
df['Faza_Bolesti'] = df['Category'].map(mapa_kategorija)

# 3. Grupna statistika: Prosečne vrednosti enzima po fazama bolesti
print("--- PROSEČNE VREDNOSTI ENZIMA JETRE PO FAZAMA BOLESTI ---")
enzimi_statistika = df.groupby('Faza_Bolesti')[['AST', 'ALT', 'BIL', 'ALB']].mean()
print(enzimi_statistika, "\n")


# --- VIZUELIZACIJA PODATAKA ---
sns.set_theme(style="ticks")

# GRAFIKON 1: Distribucija AST i ALT enzima kroz faze bolesti (Box-plot)
# AST i ALT su ključni indikatori oštećenja ćelija jetre
plt.figure(figsize=(12, 6))
plt.subplot(1, 2, 1)
sns.boxplot(data=df, x='Faza_Bolesti', y='AST', palette='Oranges', order=['Zdravi', 'Hepatitis C', 'Fibroza', 'Ciroza'])
plt.title('Nivo AST enzima po fazama', fontsize=12, fontweight='bold')
plt.xlabel('Zdravstveni status')
plt.ylabel('AST (U/L)')

plt.subplot(1, 2, 2)
sns.boxplot(data=df, x='Faza_Bolesti', y='ALT', palette='Purples', order=['Zdravi', 'Hepatitis C', 'Fibroza', 'Ciroza'])
plt.title('Nivo ALT enzima po fazama', fontsize=12, fontweight='bold')
plt.xlabel('Zdravstveni status')
plt.ylabel('ALT (U/L)')

plt.tight_layout()
plt.savefig('1_hcv_enzimi_ostecenja.png')
plt.close()
print("📊 Grafikon 1 sačuvan kao '1_hcv_enzimi_ostecenja.png'")


# GRAFIKON 2: Odnos Albumina i Bilirubina (Scatter plot sa trendom)
# Pokazuje kako sa progresijom bolesti opada sintetska funkcija jetre (Albumin), a raste žučni pigment (Bilirubin)
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x='ALB', y='BIL', hue='Faza_Bolesti', palette='Set1', alpha=0.8, s=60)
plt.title('Korelacija Albumina i Bilirubina u progresiji HCV-a', fontsize=14, fontweight='bold')
plt.xlabel('Albumin - Proteinska funkcija (g/L)', fontsize=12)
plt.ylabel('Bilirubin - Žučni pigment (µmol/L)', fontsize=12)
plt.legend(title='Faza bolesti')
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig('2_hcv_funkcija_jetre.png')
plt.close()
print("📊 Grafikon 2 sačuvan kao '2_hcv_funkcija_jetre.png'")

print("\n🎉 Izvanredno! Napredna biostatistička analiza je završena, a grafikoni oštećenja jetre su sačuvani.")