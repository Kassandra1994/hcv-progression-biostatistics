# 🧬 Biostatistička Analiza Progresije Hepatitis C Virusa (HCV)

Ovaj projekat se bavi naprednom biostatističkom analizom i vizuelizacijom laboratorijskih i biohemijskih parametara kod pacijenata zaraženih Hepatitisom C. Analiza prati progresiju bolesti kroz različite faze (Hepatitis, Fibroza, Ciroza) u poređenju sa zdravom kontrolnom grupom.

## 📊 O Skupu Podataka (Dataset)
Dataset obuhvata podatke za **615 pacijenata** i pratećih **13 laboratorijskih parametara** preuzetih sa UCI Machine Learning repozitorijuma. Ključni parametri uključuju enzime jetre (**AST, ALT, ALP, GGT**), proteinsku funkciju (**ALB, CHE**) i pigmente (**BIL**).

## 🛠️ Primenjene Metode i Čišćenje Podataka
- **Data Imputation:** Identifikovani su nedostajući laboratorijski nalazi (npr. ALP, CHOL) i uspešno zamenjeni medijanskim vrednostima unutar grupa kako bi se očuvao integritet uzorka.
- **Deskriptivna grupna statistika:** Izračunate su prosečne vrednosti ključnih biomarkera kroz sve patološke faze bolesti.

## 📈 Ključni Medicinski Zaključci
1. **Snažan skok AST enzima:** Prosek AST-a raste sa normalnih **26.5 U/L** (kod zdravih donora) na čak **107.4 U/L** kod pacijenata sa cirozom, što direktno oslikava nivo nekroze ćelija jetre.
2. **Fenomen ALT enzima:** ALT beleži najviše vrednosti u akutnoj fazi Hepatitis C infekcije (**86.6 U/L**), dok u terminalnoj cirozi opada usled masovnog gubitka funkcionalnog parenhima jetre.
3. **Retencija Bilirubina:** Vrednosti bilirubina drastično skaču u fazi ciroze (**59.1 µmol/L** u odnosu na zdravih **8.5 µmol/L**), što ukazuje na tešku opstrukciju i gubitak ekskretorne funkcije jetre.

## 📁 Sadržaj Repozitorijuma
- `preuzmi_podatke.py` - Skripta za automatizovano povlačenje podataka sa medicinskih servera.
- `analiza_hcv.py` - Glavna Python skripta za čišćenje podataka, statistiku i generisanje grafikona.
- `hcv_podaci.csv` - Skup podataka sa preko 600 ispitanika.
- `1_hcv_enzimi_ostecenja.png` - Box-plot poređenje AST/ALT enzima.
- `2_hcv_funkcija_jetre.png` - Scatter-plot korelacije Albumina i Bilirubina.