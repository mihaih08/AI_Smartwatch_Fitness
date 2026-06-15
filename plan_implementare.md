# Plan de implementare pe 2 etape

## Proiect: Monitorizarea starii de sanatate cu ajutorul SmartWatch

Proiectul urmareste analiza datelor colectate de dispozitive purtabile, precum Apple Watch si Fitbit, pentru obtinerea unor informatii utile despre activitatea fizica si starea generala a utilizatorilor. Datele analizate includ informatii precum pasi, ritm cardiac, calorii arse, distanta parcursa, dispozitivul utilizat si tipul activitatii fizice.

---

## Etapa 1: Definirea problemei si analiza datelor de intrare

In prima etapa, scopul principal este intelegerea problemei abordate si analiza initiala a dataset-ului utilizat. Aceasta etapa are rolul de a pregati datele pentru analiza ulterioara si pentru dezvoltarea modelului din etapa a doua.

### 1. Definirea problemei

Problema principala a proiectului este determinarea modului in care datele colectate de smartwatch-uri pot fi utilizate pentru a analiza activitatea fizica si indicatorii fiziologici ai utilizatorilor.

Prin acest proiect se urmareste transformarea datelor brute colectate de dispozitive purtabile in informatii utile, care pot ajuta la intelegerea nivelului de activitate fizica, a intensitatii efortului si a diferentelor dintre dispozitive.

### 2. Obiectivele etapei 1

Obiectivele acestei etape sunt:

- intelegerea contextului si a scopului proiectului;
- identificarea sursei de date;
- descrierea dataset-ului utilizat;
- incarcarea datelor in Python;
- verificarea structurii dataset-ului;
- analiza tipurilor de date;
- verificarea valorilor lipsa;
- verificarea duplicatelor;
- identificarea valorilor extreme sau anormale;
- realizarea unei analize exploratorii initiale.

### 3. Dataset utilizat

Pentru acest proiect a fost utilizat dataset-ul public **Apple Watch and Fitbit Data**, disponibil pe platforma Kaggle.

Dataset-ul contine date colectate de la participanti care au folosit dispozitive Apple Watch si Fitbit. Aceste date sunt utile pentru analiza activitatii fizice si a unor indicatori fiziologici.

Fisierele disponibile in dataset sunt:

- `aw_fb_data.csv`
- `data_for_weka_aw.csv`
- `data_for_weka_fb.csv`

Pentru analiza principala se va utiliza fisierul:

```text
aw_fb_data.csv