# Plan de implementare proiect

## Monitorizarea starii de sanatate cu ajutorul SmartWatch

## 1. Descriere generala a proiectului

Proiectul are ca scop analiza datelor colectate de dispozitive purtabile, precum Apple Watch si Fitbit, pentru identificarea unor informatii relevante despre activitatea fizica si starea generala a utilizatorilor.

Datele analizate provin dintr-un dataset public disponibil pe Kaggle, numit **Apple Watch and Fitbit Data**. Acesta contine informatii precum varsta, genul, inaltimea, greutatea, numarul de pasi, ritmul cardiac, caloriile arse, distanta parcursa, tipul dispozitivului si tipul activitatii fizice.

Prin acest proiect se urmareste utilizarea tehnicilor de analiza a datelor si Business Intelligence pentru transformarea datelor brute in informatii utile. In prima etapa se va realiza definirea problemei si analiza datelor de intrare, iar in etapa a doua se va dezvolta modelul si se vor propune imbunatatiri.

---

## 2. Scopul proiectului

Scopul proiectului este de a analiza datele colectate de smartwatch-uri pentru a intelege mai bine activitatea fizica a utilizatorilor si modul in care diferiti indicatori, precum pasii, ritmul cardiac, caloriile si distanta, pot fi folositi pentru monitorizarea starii de sanatate.

Proiectul urmareste sa ofere o imagine clara asupra comportamentului utilizatorilor in timpul mai multor tipuri de activitati fizice si sa permita compararea datelor colectate de doua dispozitive diferite: Apple Watch si Fitbit.

---

## 3. Obiectivele proiectului

Obiectivele principale ale proiectului sunt:

- definirea clara a problemei analizate;
- identificarea si descrierea dataset-ului utilizat;
- incarcarea si analiza initiala a datelor;
- verificarea calitatii datelor;
- analiza variabilelor relevante pentru activitatea fizica;
- compararea datelor colectate de Apple Watch si Fitbit;
- dezvoltarea unui model pentru analiza sau clasificarea activitatilor fizice;
- evaluarea performantei modelului;
- realizarea unor vizualizari relevante;
- formularea concluziilor si propunerea unor imbunatatiri.

---

## 5. Dataset utilizat

Pentru acest proiect se utilizeaza dataset-ul **Apple Watch and Fitbit Data**, descarcat de pe platforma Kaggle.

Dataset-ul contine date colectate de la participanti care au purtat dispozitive Apple Watch si Fitbit. Datele sunt utile pentru analiza activitatii fizice si includ indicatori precum pasi, ritm cardiac, calorii, distanta si tipul activitatii.

Fisierele disponibile in dataset sunt:

- `aw_fb_data.csv`
- `data_for_weka_aw.csv`
- `data_for_weka_fb.csv`

Fisierul principal folosit in analiza este `aw_fb_data.csv`.

Acest fisier este ales deoarece contine date combinate pentru Apple Watch si Fitbit si include coloana `device`, care permite compararea intre cele doua dispozitive.

---

## 6. Variabile principale din dataset

Principalele variabile analizate sunt:

| Coloana | Descriere |
|---|---|
| `age` | Varsta participantului |
| `gender` | Genul participantului |
| `height` | Inaltimea participantului |
| `weight` | Greutatea participantului |
| `steps` | Numarul de pasi |
| `hear_rate` | Ritmul cardiac masurat |
| `calories` | Calorii arse |
| `distance` | Distanta parcursa |
| `entropy_heart` | Indicator derivat din ritmul cardiac |
| `entropy_setps` | Indicator derivat din numarul de pasi |
| `resting_heart` | Ritmul cardiac in repaus |
| `corr_heart_steps` | Corelatia dintre ritm cardiac si pasi |
| `norm_heart` | Ritm cardiac normalizat |
| `intensity_karvonen` | Intensitatea efortului calculata prin metoda Karvonen |
| `sd_norm_heart` | Deviatia standard a ritmului cardiac normalizat |
| `steps_times_distance` | Indicator calculat pe baza pasilor si distantei |
| `device` | Dispozitivul utilizat: Apple Watch sau Fitbit |
| `activity` | Tipul activitatii fizice |

---

# 7. Plan de implementare

Proiectul este impartit in doua etape principale:

- **Etapa 1: Definirea problemei si analiza datelor de intrare**
- **Etapa 2: Dezvoltarea modelului si imbunatatiri**

---

# Etapa 1: Definirea problemei si analiza datelor de intrare

## 7.1 Scopul etapei 1

Scopul primei etape este intelegerea problemei abordate, identificarea datelor disponibile si analiza initiala a dataset-ului. Aceasta etapa are rolul de a pregati datele pentru partea de modelare si analiza avansata din etapa a doua.

In aceasta etapa nu se urmareste dezvoltarea modelului final, ci intelegerea structurii datelor, verificarea calitatii acestora si identificarea variabilelor importante.

---

## 7.2 Activitati etapa 1

### 7.2.1 Definirea problemei

In aceasta activitate se va formula problema principala a proiectului.

Se va explica faptul ca dispozitivele purtabile colecteaza cantitati mari de date despre activitatea fizica, dar aceste date trebuie analizate si interpretate pentru a deveni utile.

Problema va fi definita astfel:

**Analiza datelor colectate de Apple Watch si Fitbit pentru identificarea unor informatii utile despre activitatea fizica, ritmul cardiac, caloriile arse si intensitatea efortului utilizatorilor.**

---

### 7.2.2 Stabilirea obiectivelor de analiza

In prima etapa se vor stabili obiectivele care vor ghida analiza.

Obiectivele sunt:

- analiza structurii dataset-ului;
- identificarea variabilelor relevante;
- verificarea datelor lipsa;
- verificarea duplicatelor;
- analizarea distributiei activitatilor;
- analizarea distributiei pe dispozitive;
- calcularea statisticilor descriptive;
- observarea relatiei dintre pasi, calorii, ritm cardiac si distanta;
- pregatirea datelor pentru etapa a doua.

---

### 7.2.3 Incarcarea datelor

Datele vor fi incarcate in Python folosind biblioteca `pandas`.

In aceasta activitate se vor incarca cele trei fisiere disponibile in dataset:

- `aw_fb_data.csv`
- `data_for_weka_aw.csv`
- `data_for_weka_fb.csv`

Pentru analiza principala se va utiliza fisierul `aw_fb_data.csv`, deoarece acesta contine date combinate pentru Apple Watch si Fitbit.

Dupa incarcarea datelor, se vor verifica:

- primele randuri din dataset;
- dimensiunea dataset-ului;
- lista coloanelor disponibile;
- tipurile de date;
- structura generala a fisierelor.

---

### 7.2.4 Descrierea dataset-ului

In aceasta activitate se vor descrie fisierele existente si motivul pentru care este ales fisierul principal `aw_fb_data.csv`.

Se va mentiona ca acest fisier contine atat date Apple Watch, cat si date Fitbit, ceea ce permite compararea dispozitivelor.

Se vor documenta:

- numarul de randuri;
- numarul de coloane;
- tipurile variabilelor;
- variabilele numerice;
- variabilele categorice;
- activitatile disponibile;
- dispozitivele disponibile.

---

### 7.2.5 Verificarea calitatii datelor

In aceasta etapa se va analiza calitatea datelor pentru a identifica eventualele probleme care pot afecta rezultatele.

Se vor verifica:

- valorile lipsa;
- duplicatele;
- valorile extreme;
- valorile imposibile sau neobisnuite;
- distributia inregistrarilor pe dispozitive;
- distributia inregistrarilor pe tipuri de activitate;
- consistenta denumirilor coloanelor.

Aceasta analiza ajuta la intelegerea calitatii datelor si la identificarea eventualelor probleme care trebuie tratate inainte de modelare.

---

### 7.2.6 Curatarea initiala a datelor

In cazul in care exista coloane inutile, acestea vor fi eliminate.

De asemenea, unele coloane pot fi redenumite pentru claritate. De exemplu:

- `hear_rate` poate fi redenumita in `heart_rate`;
- `entropy_setps` poate fi redenumita in `entropy_steps`.

Scopul acestei curatari este ca dataset-ul sa fie mai usor de inteles si de folosit in etapa urmatoare.

---

### 7.2.7 Analiza exploratorie initiala

In aceasta activitate se vor calcula statistici descriptive pentru variabilele numerice.

Vor fi analizate variabile precum:

- pasi;
- ritm cardiac;
- calorii;
- distanta;
- intensitatea efortului;
- ritmul cardiac in repaus;
- greutate;
- inaltime;
- varsta.

Se vor realiza vizualizari simple pentru intelegerea distributiei datelor si a relatiilor dintre variabile.

Exemple de analize exploratorii:

- distributia numarului de pasi;
- distributia caloriilor arse;
- distributia ritmului cardiac;
- comparatie intre Apple Watch si Fitbit;
- relatie intre pasi si calorii;
- relatie intre ritm cardiac si calorii;
- relatie intre distanta si pasi;
- distributia activitatilor fizice.

---

### 7.2.8 Concluzii preliminare etapa 1

La finalul primei etape, se vor formula concluzii preliminare despre date.

Exemple de concluzii:

- dataset-ul contine date relevante pentru analiza activitatii fizice;
- variabilele principale sunt pasi, ritm cardiac, calorii, distanta, dispozitiv si activitate;
- datele permit compararea intre Apple Watch si Fitbit;
- datele permit clasificarea sau analiza activitatilor fizice;
- nu exista variabile directe despre somn, deci analiza se va concentra pe activitate fizica si indicatori fiziologici;
- dataset-ul poate fi folosit pentru dezvoltarea unui model in etapa a doua.

---

## 7.3 Livrabile etapa 1

Livrabilele pentru etapa 1 sunt:

- document cu definirea problemei;
- descrierea dataset-ului;
- tabel cu variabilele principale;
- cod pentru incarcarea datelor;
- verificarea dimensiunii dataset-ului;
- verificarea tipurilor de date;
- analiza valorilor lipsa;
- analiza duplicatelor;
- statistici descriptive;
- grafice exploratorii simple;
- concluzii preliminare.

---

# Etapa 2: Dezvoltarea modelului si imbunatatiri

## 8.1 Scopul etapei 2

Scopul etapei a doua este dezvoltarea unei solutii de analiza pe baza datelor pregatite in etapa 1. In aceasta etapa se va realiza preprocesarea avansata, dezvoltarea unui model, evaluarea rezultatelor si imbunatatirea solutiei.

Modelul poate avea ca obiectiv clasificarea tipului de activitate fizica pe baza variabilelor colectate de smartwatch-uri.

---

## 8.2 Activitati etapa 2

### 8.2.1 Preprocesarea avansata a datelor

Inainte de dezvoltarea modelului, dataset-ul va fi pregatit pentru antrenare si testare.

Activitatile includ:

- eliminarea coloanelor inutile;
- tratarea valorilor extreme;
- redenumirea finala a coloanelor;
- transformarea variabilelor categorice in format numeric;
- normalizarea sau standardizarea variabilelor numerice;
- alegerea variabilelor de intrare;
- alegerea variabilei tinta;
- impartirea datelor in set de antrenare si set de testare.

Exemplu de variabila tinta:

- `activity`

Exemple de variabile de intrare:

- `steps`
- `heart_rate`
- `calories`
- `distance`
- `resting_heart`
- `norm_heart`
- `intensity_karvonen`
- `steps_times_distance`
- `device`

---

### 8.2.2 Alegerea modelului

Se va alege un model de machine learning pentru clasificarea activitatii fizice.

Modele posibile:

- Decision Tree;
- Random Forest;
- K-Nearest Neighbors;
- Logistic Regression;
- Support Vector Machine.

Pentru inceput, se poate folosi un model simplu, precum Decision Tree, iar apoi se pot testa modele mai performante, precum Random Forest.

---

### 8.2.3 Antrenarea modelului

Datele vor fi impartite in doua seturi:

- set de antrenare;
- set de testare.

Modelul va fi antrenat pe setul de antrenare si testat pe setul de testare. Scopul este ca modelul sa invete tiparele din date si sa poata prezice tipul de activitate fizica pentru inregistrari noi.

---

### 8.2.4 Evaluarea modelului

Performanta modelului va fi evaluata folosind metrici specifice clasificarii.

Metrici utilizate:

- acuratete;
- precizie;
- recall;
- F1-score;
- matrice de confuzie.

Scopul evaluarii este de a observa cat de bine poate modelul sa identifice activitatea fizica pe baza datelor disponibile.

---

### 8.2.5 Compararea modelelor

Dupa dezvoltarea modelului de baza, se pot testa mai multi algoritmi pentru a identifica modelul cu cea mai buna performanta.

Se pot compara:

- Decision Tree;
- Random Forest;
- KNN;
- Logistic Regression;
- SVM.

Criteriile de comparare pot fi:

- acuratete;
- F1-score;
- timp de antrenare;
- interpretabilitate;
- stabilitatea rezultatelor.

---

### 8.2.6 Realizarea dashboard-ului BI

Pe langa modelul de clasificare, se poate realiza si un dashboard pentru vizualizarea datelor si rezultatelor.

Dashboard-ul poate fi realizat in Power BI, Tableau sau Python.

Vizualizari posibile:

- numarul mediu de pasi pe activitate;
- caloriile medii arse pe activitate;
- ritmul cardiac mediu pe activitate;
- distanta parcursa pe activitate;
- comparatie intre Apple Watch si Fitbit;
- distributia participantilor dupa varsta si gen;
- distributia activitatilor;
- compararea intensitatii efortului intre activitati.

---

### 8.2.7 Interpretarea rezultatelor

Dupa obtinerea rezultatelor, se va realiza interpretarea acestora.

Se vor analiza:

- care activitati sunt cel mai usor de clasificat;
- care activitati sunt confundate intre ele;
- ce variabile influenteaza cel mai mult clasificarea;
- ce diferente apar intre Apple Watch si Fitbit;
- cum se coreleaza pasii cu distanta si caloriile;
- cum variaza ritmul cardiac in functie de activitate.

---

### 8.2.8 Imbunatatiri

Pentru imbunatatirea proiectului se pot aplica mai multe metode.

Imbunatatiri posibile:

- optimizarea hiperparametrilor modelului;
- testarea mai multor modele;
- eliminarea valorilor extreme;
- selectia celor mai importante variabile;
- echilibrarea claselor, daca unele activitati au prea putine exemple;
- imbunatatirea dashboard-ului;
- adaugarea unor indicatori noi;
- compararea mai detaliata intre dispozitive;
- documentarea limitarilor dataset-ului.

---

## 8.3 Livrabile etapa 2

Livrabilele pentru etapa a doua sunt:

- dataset curatat si pregatit pentru modelare;
- cod pentru preprocesarea datelor;
- model de clasificare a activitatii;
- evaluarea performantei modelului;
- compararea mai multor modele;
- grafice si vizualizari;
- dashboard BI;
- interpretarea rezultatelor;
- concluzii finale;
- propuneri de imbunatatire;
- prezentarea finala a proiectului.

---

# 9. Calendar orientativ de lucru

## Etapa 1

Activitati:

- definirea problemei;
- descrierea dataset-ului;
- incarcarea datelor;
- verificarea structurii datelor;
- analiza valorilor lipsa si a duplicatelor;
- analiza exploratorie initiala;
- redactarea documentului pentru prima prezentare.

Rezultat:

- document de etapa 1;
- cod pentru analiza initiala;
- grafice exploratorii simple.

---

## Etapa 2

Activitati:

- curatarea avansata a datelor;
- pregatirea datelor pentru modelare;
- dezvoltarea modelului;
- evaluarea modelului;
- realizarea dashboard-ului;
- interpretarea rezultatelor;
- redactarea concluziilor finale;
- pregatirea prezentarii finale.

Rezultat:

- model functional;
- dashboard;
- raport final;
- prezentare finala.

---

# 10. Impartirea responsabilitatilor in echipa

Proiectul poate fi impartit intre cei trei membri ai echipei astfel:

## Membrul 1: Documentare si definirea problemei

Responsabilitati:

- redactarea contextului proiectului;
- definirea problemei;
- stabilirea obiectivelor;
- documentarea sursei de date;
- redactarea partii teoretice;
- bibliografie.

## Membrul 2: Analiza datelor de intrare

Responsabilitati:

- incarcarea datelor in Python;
- verificarea structurii dataset-ului;
- analiza valorilor lipsa;
- analiza duplicatelor;
- statistici descriptive;
- grafice exploratorii;
- pregatirea datelor pentru etapa 2.

## Membrul 3: Modelare si vizualizare

Responsabilitati:

- pregatirea datelor pentru model;
- dezvoltarea modelului;
- evaluarea modelului;
- realizarea dashboard-ului;
- interpretarea rezultatelor;
- propunerea imbunatatirilor.

---

# 11. Tehnologii utilizate

Pentru implementarea proiectului se pot utiliza urmatoarele tehnologii:

- Python;
- Pandas;
- Matplotlib;
- Scikit-learn;
- Jupyter Notebook sau PyCharm;
- Power BI sau Tableau;
- GitHub pentru versionarea codului;
- Markdown pentru documentatie.

---

# 12. Rezultate asteptate

La finalul proiectului se asteapta obtinerea urmatoarelor rezultate:

- definirea clara a problemei;
- intelegerea dataset-ului;
- analiza calitatii datelor;
- identificarea variabilelor relevante;
- model pentru clasificarea activitatii fizice;
- evaluarea modelului;
- dashboard cu vizualizari relevante;
- interpretarea rezultatelor;
- concluzii privind utilizarea datelor de smartwatch pentru monitorizarea activitatii fizice.

---

# 13. Limitari ale proiectului

Proiectul poate avea urmatoarele limitari:

- dataset-ul nu contine date despre somn;
- datele sunt limitate la anumite activitati fizice;
- numarul de participanti poate fi redus;
- datele pot fi colectate intr-un interval scurt de timp;
- valorile pot diferi intre Apple Watch si Fitbit din cauza senzorilor si metodelor de calcul diferite;
- rezultatele nu pot fi considerate diagnostic medical.

---

# 14. Concluzie

Proiectul propune analiza datelor colectate de dispozitive purtabile pentru monitorizarea activitatii fizice si a unor indicatori fiziologici. Prin utilizarea datelor provenite de la Apple Watch si Fitbit, proiectul permite compararea dispozitivelor si analiza relatiei dintre pasi, ritm cardiac, calorii, distanta si tipul activitatii.

Implementarea este organizata in doua etape. Prima etapa se concentreaza pe definirea problemei si analiza datelor de intrare, iar a doua etapa se concentreaza pe dezvoltarea modelului, evaluarea acestuia si imbunatatirea rezultatelor.

Prin acest proiect, datele brute colectate de smartwatch-uri sunt transformate in informatii utile, care pot sprijini intelegerea activitatii fizice si monitorizarea generala a starii de sanatate.