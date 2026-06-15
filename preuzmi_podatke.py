import pandas as pd

# Link do zvaničnog HCV dataseta sa UCI Machine Learning repozitorijuma
url = "https://archive.ics.uci.edu/ml/machine-learning-databases/00571/hcvdat0.csv"

try:
    print("⏳ Preuzimam veliki HCV dataset sa interneta...")
    df = pd.read_csv(url)
    
    # Brišemo prvu kolonu koja je samo redni broj (indeks)
    if 'Unnamed: 0' in df.columns:
        df = df.drop(columns=['Unnamed: 0'])
        
    # Čuvamo ga lokalno pod čistim imenom
    df.to_csv('hcv_podaci.csv', index=False)
    print("✅ Uspešno! Kreiran je fajl 'hcv_podaci.csv' sa preko 600 pacijenata.")
    print(f"Ukupno redova (pacijenata): {df.shape[0]}, Ukupno kolona (parametara): {df.shape[1]}")
    
except Exception as e:
    print(f"❌ Greška pri preuzimanju: {e}")