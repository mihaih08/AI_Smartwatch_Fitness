# SmartWatch Health BI 🏃‍♂️⌚

Sistem de analiză a datelor colectate de smartwatch-uri (Apple Watch și Fitbit) pentru predicția activității fizice, analiza ritmului cardiac și calculul unui scor de fitness personalizat.

---

## 📋 Cuprins

- [Descriere](#descriere)
- [Funcționalități](#funcționalități)
- [Arhitectura proiectului](#arhitectura-proiectului)
- [Dataset](#dataset)
- [Instalare](#instalare)
- [Utilizare](#utilizare)
- [Module](#module)
- [Output-uri](#output-uri)
- [Interfața web](#interfața-web)

---

## Descriere

**SmartWatch Health BI** este o aplicație de tip Business Intelligence care procesează date brute de la smartwatch-uri și le transformă în informații utile despre sănătatea și activitatea fizică a utilizatorilor.

Proiectul combină tehnici de **machine learning** cu analiza cardiacă bazată pe **formula Karvonen** pentru a oferi:
- predicție automată a tipului de activitate fizică
- clasificare a intensității efortului cardiac
- un scor numeric agregat de fitness

---

## Funcționalități

| Funcționalitate | Descriere |
|---|---|
| 🤖 **Predicție activitate** | Clasifică automat activitatea (mers, alergat, stat etc.) pe baza datelor senzorilor |
| ❤️ **Analiză ritm cardiac** | Calculează zona cardiacă și generează interpretări în limbaj natural |
| 📊 **Fitness Score** | Scor numeric 0–100 bazat pe pași, calorii, distanță și intensitate Karvonen |
| 🧹 **Curățare date** | Eliminare coloane irelevante, redenumire, eliminare valori lipsă |
| 💾 **Export CSV** | Toate rezultatele sunt exportate în fișiere CSV în folderul `outputs/` |
| 🌐 **Interfață web** | Aplicație Streamlit interactivă pentru predicții în timp real |

---

## Arhitectura proiectului

```
FitnessAI/
│
├── data/
│   └── aw_fb_data.csv              # Dataset original (Apple Watch + Fitbit)
│
├── src/
│   ├── config.py                   # Căi fișiere și configurare globală
│   ├── load_data.py                # Încărcare dataset
│   ├── clean_data.py               # Curățare și validare date
│   ├── fitness_score.py            # Calcul Fitness Score (0–100)
│   ├── heart_rate_analysis.py      # Analiză ritm cardiac (zone Karvonen)
│   ├── train_models.py             # Antrenare și evaluare modele ML
│   ├── final_output.py             # Tabel final cu predicții
│   ├── visualizations.py           # Grafice și vizualizări
│   ├── main.py                     # Script principal (pipeline complet)
│   └── app.py                      # Interfață web Streamlit
│
├── outputs/                        # Fișiere CSV generate automat
├── analiza.ipynb                   # Notebook exploratoriu
├── requirements.txt
└── README.md
```

### Fluxul de date

```
aw_fb_data.csv
      │
      ▼
  load_data.py  ──→  clean_data.py
                           │
              ┌────────────┼─────────────┐
              ▼            ▼             ▼
    fitness_score.py  heart_rate_    train_models.py
                      analysis.py
              │            │             │
              └────────────┴─────────────┘
                           │
                      final_output.py
                           │
                      outputs/ (CSV)
```

---

## Dataset

Fișierul `data/aw_fb_data.csv` conține înregistrări de la două tipuri de smartwatch-uri:

| Coloană | Descriere |
|---|---|
| `steps` | Numărul de pași înregistrați |
| `heart_rate` | Ritmul cardiac măsurat (bpm) |
| `calories` | Calorii arse |
| `distance` | Distanța parcursă |
| `resting_heart` | Ritmul cardiac de repaus |
| `norm_heart` | Ritmul cardiac normalizat |
| `intensity_karvonen` | Intensitate relativă calculată prin formula Karvonen |
| `sd_norm_heart` | Deviația standard a ritmului cardiac normalizat |
| `steps_times_distance` | Produs pași × distanță (feature derivat) |
| `device` | Tipul dispozitivului (`apple watch` / `fitbit`) |
| `gender` | Genul utilizatorului |
| `age` | Vârsta |
| `height` | Înălțimea (cm) |
| `weight` | Greutatea (kg) |
| `activity` | **Eticheta țintă** – tipul de activitate |

---

## Instalare

### Cerințe

- Python 3.8+
- pip

### Pași

```bash
# 1. Clonează sau descarcă proiectul
cd FitnessAI

# 2. Creează un mediu virtual
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux / macOS
source .venv/bin/activate

# 3. Instalează dependențele
pip install pandas scikit-learn streamlit
```

---

## Utilizare

### Pipeline complet (analiză + antrenare modele + export CSV)

```bash
cd src
python main.py
```

Acesta rulează în ordine:
1. Încarcă și curăță datele
2. Calculează Fitness Score pentru fiecare înregistrare
3. Realizează analiza ritmului cardiac
4. Antrenează și evaluează 4 modele de clasificare
5. Generează tabelul final cu predicții
6. Exportă toate rezultatele în `outputs/`

### Interfața web interactivă

```bash
cd src
streamlit run app.py
```

Deschide automat browserul la `http://localhost:8501`.

---

## Module

### `config.py`
Definește toate căile de fișiere folosind `pathlib.Path`. Modifică aici căile dacă muți proiectul.

---

### `clean_data.py`
Curăță dataset-ul brut:
- Elimină coloane inutile (`Unnamed: 0`, `X1`)
- Redenumește coloane cu typo-uri (`hear_rate` → `heart_rate`)
- Elimină rândurile cu valori lipsă (`dropna`)
- Afișează distribuțiile pe activitate și dispozitiv

---

### `heart_rate_analysis.py`
Analizează intensitatea cardiacă folosind **formula Karvonen**:

```
intensity_karvonen = (heart_rate - resting_heart) / (max_heart - resting_heart)
```

**Zone cardiace:**

| Karvonen | Zonă |
|---|---|
| < 0.05 | Efort foarte redus |
| 0.05 – 0.15 | Efort redus |
| 0.15 – 0.30 | Efort moderat |
| 0.30 – 0.60 | Efort ridicat |
| ≥ 0.60 | Efort foarte ridicat |

Generează mesaje interpretative combinate cu tipul de activitate și exportă rezumate pe activitate și pe dispozitiv.

---

### `fitness_score.py`
Calculează un **scor de fitness 0–100** folosind o formulă ponderată:

```
fitness_score = (steps_norm × 0.30 +
                 calories_norm × 0.25 +
                 intensity_karvonen_norm × 0.25 +
                 distance_norm × 0.20) × 100
```

Normalizarea se face cu `MinMaxScaler` față de întreg dataset-ul.

**Niveluri:**

| Scor | Nivel |
|---|---|
| 0 – 24 | Nivel scăzut |
| 25 – 49 | Nivel moderat |
| 50 – 74 | Nivel bun |
| 75 – 100 | Nivel foarte bun |

---

### `train_models.py`
Antrenează și compară **4 algoritmi de clasificare** pentru predicția activității:

| Model | Date | Parametri |
|---|---|---|
| Decision Tree | Neescalate | `max_depth=5` |
| Random Forest | Neescalate | `100 arbori`, `max_depth=10` |
| K-Nearest Neighbors | Scalate (StandardScaler) | `k=5` |
| Logistic Regression | Scalate (StandardScaler) | `max_iter=1000` |

Split: **80% antrenare / 20% testare**, stratificat pe clase.

Afișează pentru fiecare model: acuratețe, raport de clasificare, matrice de confuzie.

---

### `final_output.py`
Creează tabelul final cu:
- datele originale ale înregistrărilor din setul de test
- activitatea reală vs. activitatea prezisă
- statusul predicției (`Corect` / `Greșit`)
- Fitness Score calculat anterior

---

## Output-uri

Toate fișierele sunt generate automat în folderul `outputs/`:

| Fișier | Conținut |
|---|---|
| `aw_fb_clean.csv` | Dataset curățat |
| `fitness_score_table.csv` | Tabel cu scoruri fitness (ordinea originală) |
| `fitness_score_table_sorted.csv` | Tabel sortat descrescător după scor |
| `heart_rate_analysis.csv` | Tabel cu zone și interpretări cardiace |
| `heart_rate_by_activity.csv` | Rezumat cardiac grupat pe activitate |
| `heart_rate_by_device.csv` | Rezumat cardiac grupat pe dispozitiv |
| `model_results.csv` | Comparație acuratețe modele |
| `feature_importance.csv` | Importanța feature-urilor (Random Forest) |
| `final_predictions_with_fitness_score.csv` | Tabel complet: predicții + fitness score |

---

## Interfața web

Aplicația Streamlit (`app.py`) oferă:

- **Metrici generale**: număr înregistrări, model folosit, acuratețe
- **Formular de input**: date demografice + date smartwatch + indicatori calculați
- **3 butoane de analiză**:
  - `Prezice activitatea` → clasificare prin Random Forest
  - `Analiza ritm cardiac` → zonă Karvonen + interpretare + tabel indicatori
  - `Calculează Fitness Score` → scor 0–100 + nivel + progress bar + detalii ponderi
- **Preview dataset**: primele 20 de înregistrări + coloanele modelului

> **Notă:** Modelul este antrenat la pornirea aplicației și este stocat în cache (`@st.cache_resource`) pentru performanță optimă.
