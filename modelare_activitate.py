import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import MinMaxScaler


# ============================================================
# 1. Incarcarea dataset-ului
# ============================================================

aw_fb = pd.read_csv("data/aw_fb_data.csv")

print("Dataset incarcat cu succes.")
print("Dimensiune initiala:", aw_fb.shape)
print()


# ============================================================
# 2. Curatare initiala
# ============================================================

aw_fb_clean = aw_fb.copy()

# Eliminam coloanele inutile daca exista
aw_fb_clean = aw_fb_clean.drop(columns=["Unnamed: 0", "X1"], errors="ignore")


# Redenumim coloanele scrise gresit
aw_fb_clean = aw_fb_clean.rename(columns={
    "hear_rate": "heart_rate",
    "entropy_setps": "entropy_steps"
})

# ============================================================
# FITNESS SCORE
# ============================================================

fitness_data = aw_fb_clean.copy()

# Coloanele folosite pentru calcularea scorului
score_columns = [
    "steps",
    "calories",
    "distance",
    "intensity_karvonen"
]

# Verificam ca toate coloanele exista in dataset
score_columns = [
    col for col in score_columns
    if col in fitness_data.columns
]

print("Coloane folosite pentru Fitness Score:")
print(score_columns)
print()

# Normalizam valorile intre 0 si 1
scaler_score = MinMaxScaler()

normalized_values = scaler_score.fit_transform(
    fitness_data[score_columns]
)

normalized_df = pd.DataFrame(
    normalized_values,
    columns=[col + "_norm" for col in score_columns],
    index=fitness_data.index
)

# Adaugam coloanele normalizate in dataset
fitness_data = pd.concat([fitness_data, normalized_df], axis=1)

# Calculam Fitness Score intre 0 si 100
fitness_data["fitness_score"] = (
    fitness_data["steps_norm"] * 0.30 +
    fitness_data["calories_norm"] * 0.25 +
    fitness_data["distance_norm"] * 0.20 +
    fitness_data["intensity_karvonen_norm"] * 0.25
) * 100

# Rotunjim scorul
fitness_data["fitness_score"] = fitness_data["fitness_score"].round(2)


# Functie pentru clasificarea scorului
def classify_fitness_score(score):
    if score < 25:
        return "Nivel scazut"
    elif score < 50:
        return "Nivel moderat"
    elif score < 75:
        return "Nivel bun"
    else:
        return "Nivel foarte bun"


# Adaugam nivelul de fitness
fitness_data["fitness_level"] = fitness_data["fitness_score"].apply(
    classify_fitness_score
)

# Afisam primele rezultate
print("Primele randuri cu Fitness Score:")
print(fitness_data[[
    "steps",
    "calories",
    "distance",
    "intensity_karvonen",
    "fitness_score",
    "fitness_level",
    "activity",
    "device"
]].head())

print()

# Distributia nivelurilor de fitness
print("Distributia nivelurilor de fitness:")
print(fitness_data["fitness_level"].value_counts())
print()

# Fitness Score mediu pe activitate
print("Fitness Score mediu pe activitate:")
print(
    fitness_data
    .groupby("activity")["fitness_score"]
    .mean()
    .sort_values()
)
print()

# Fitness Score mediu pe dispozitiv
print("Fitness Score mediu pe dispozitiv:")
print(
    fitness_data
    .groupby("device")["fitness_score"]
    .mean()
    .sort_values()
)
print()

# Salvam dataset-ul cu Fitness Score
fitness_data.to_csv("data/aw_fb_with_fitness_score.csv", index=False)

print("Dataset-ul cu Fitness Score a fost salvat in:")
print("data/aw_fb_with_fitness_score.csv")

print("Coloane dupa curatare:")
print(aw_fb_clean.columns.tolist())
print()


# ============================================================
# 3. Verificari rapide
# ============================================================

print("Valori lipsa:")
print(aw_fb_clean.isnull().sum())
print()

print("Duplicate:")
print(aw_fb_clean.duplicated().sum())
print()

print("Distributia activitatilor:")
print(aw_fb_clean["activity"].value_counts())
print()

print("Distributia dispozitivelor:")
print(aw_fb_clean["device"].value_counts())
print()


# ============================================================
# 4. Eliminarea valorilor lipsa, daca exista
# ============================================================

aw_fb_clean = aw_fb_clean.dropna()

print("Dimensiune dupa eliminarea valorilor lipsa:", aw_fb_clean.shape)
print()


from sklearn.preprocessing import MinMaxScaler

# ============================================================
# Calcul Fitness Score
# ============================================================

fitness_data = aw_fb_clean.copy()

# Selectam variabilele folosite in scor
score_columns = [
    "steps",
    "calories",
    "distance",
    "intensity_karvonen"
]

# Verificam ca toate coloanele exista
score_columns = [
    col for col in score_columns
    if col in fitness_data.columns
]

# Normalizam valorile intre 0 si 1
scaler_score = MinMaxScaler()

normalized_values = scaler_score.fit_transform(
    fitness_data[score_columns]
)

normalized_df = pd.DataFrame(
    normalized_values,
    columns=[col + "_norm" for col in score_columns],
    index=fitness_data.index
)

# Adaugam coloanele normalizate in dataset
fitness_data = pd.concat([fitness_data, normalized_df], axis=1)

# Calculam Fitness Score intre 0 si 100
fitness_data["fitness_score"] = (
    fitness_data["steps_norm"] * 0.30 +
    fitness_data["calories_norm"] * 0.25 +
    fitness_data["distance_norm"] * 0.20 +
    fitness_data["intensity_karvonen_norm"] * 0.25
) * 100

# Rotunjim scorul
fitness_data["fitness_score"] = fitness_data["fitness_score"].round(2)

print("Primele randuri cu Fitness Score:")
print(fitness_data[[
    "steps",
    "calories",
    "distance",
    "intensity_karvonen",
    "fitness_score",
    "activity",
    "device"
]].head(50))

# ============================================================
# 5. Alegerea variabilelor pentru model
# ============================================================

# Variabila tinta: ce vrem sa prezicem
target_column = "activity"

# Variabile de intrare
selected_features = [
    "steps",
    "heart_rate",
    "calories",
    "distance",
    "resting_heart",
    "norm_heart",
    "intensity_karvonen",
    "sd_norm_heart",
    "steps_times_distance",
    "device",
    "gender",
    "age",
    "height",
    "weight"
]

# Pastram doar coloanele care exista in dataset
selected_features = [
    col for col in selected_features
    if col in aw_fb_clean.columns
]

print("Variabile folosite pentru model:")
print(selected_features)
print()


# ============================================================
# 6. Construirea dataset-ului pentru modelare
# ============================================================

model_data = aw_fb_clean[selected_features + [target_column]].copy()

print("Dimensiune dataset pentru modelare:", model_data.shape)
print()


# ============================================================
# 7. Transformarea variabilelor categorice
# ============================================================

# Transformam device si gender in coloane numerice
categorical_columns = []

if "device" in model_data.columns:
    categorical_columns.append("device")

if "gender" in model_data.columns:
    categorical_columns.append("gender")

model_data = pd.get_dummies(
    model_data,
    columns=categorical_columns,
    drop_first=True
)

print("Coloane dupa transformarea variabilelor categorice:")
print(model_data.columns.tolist())
print()


# ============================================================
# 8. Codificarea variabilei tinta activity
# ============================================================

label_encoder = LabelEncoder()

model_data["activity_encoded"] = label_encoder.fit_transform(
    model_data["activity"]
)

print("Clasele activitatii:")
for index, class_name in enumerate(label_encoder.classes_):
    print(index, "=", class_name)

print()


# ============================================================
# 9. Separarea datelor in X si y
# ============================================================

X = model_data.drop(columns=["activity", "activity_encoded"])
y = model_data["activity_encoded"]

print("Dimensiune X:", X.shape)
print("Dimensiune y:", y.shape)
print()


# ============================================================
# 10. Impartirea datelor in train si test
# ============================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Dimensiune X_train:", X_train.shape)
print("Dimensiune X_test:", X_test.shape)
print()


# ============================================================
# 11. Scalarea datelor
# ============================================================

# Scalarea este importanta pentru KNN si Logistic Regression.
# Pentru Decision Tree si Random Forest nu este obligatorie,
# dar putem folosi aceleasi date scalate pentru toate modelele.

scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)


# ============================================================
# 12. Model 1: Decision Tree
# ============================================================

decision_tree = DecisionTreeClassifier(
    random_state=42,
    max_depth=5
)

decision_tree.fit(X_train, y_train)

y_pred_dt = decision_tree.predict(X_test)

accuracy_dt = accuracy_score(y_test, y_pred_dt)

print("====================================")
print("Decision Tree")
print("====================================")
print("Acuratete:", accuracy_dt)
print()
print("Classification report:")
print(classification_report(
    y_test,
    y_pred_dt,
    target_names=label_encoder.classes_
))
print("Matrice de confuzie:")
print(confusion_matrix(y_test, y_pred_dt))
print()


# ============================================================
# 13. Model 2: Random Forest
# ============================================================

random_forest = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    max_depth=10
)

random_forest.fit(X_train, y_train)

y_pred_rf = random_forest.predict(X_test)

accuracy_rf = accuracy_score(y_test, y_pred_rf)

print("====================================")
print("Random Forest")
print("====================================")
print("Acuratete:", accuracy_rf)
print()
print("Classification report:")
print(classification_report(
    y_test,
    y_pred_rf,
    target_names=label_encoder.classes_
))
print("Matrice de confuzie:")
print(confusion_matrix(y_test, y_pred_rf))
print()


# ============================================================
# 14. Model 3: K-Nearest Neighbors
# ============================================================

knn = KNeighborsClassifier(
    n_neighbors=5
)

knn.fit(X_train_scaled, y_train)

y_pred_knn = knn.predict(X_test_scaled)

accuracy_knn = accuracy_score(y_test, y_pred_knn)

print("====================================")
print("K-Nearest Neighbors")
print("====================================")
print("Acuratete:", accuracy_knn)
print()
print("Classification report:")
print(classification_report(
    y_test,
    y_pred_knn,
    target_names=label_encoder.classes_
))
print("Matrice de confuzie:")
print(confusion_matrix(y_test, y_pred_knn))
print()


# ============================================================
# 15. Model 4: Logistic Regression
# ============================================================

logistic_regression = LogisticRegression(
    max_iter=1000,
    random_state=42
)

logistic_regression.fit(X_train_scaled, y_train)

y_pred_lr = logistic_regression.predict(X_test_scaled)

accuracy_lr = accuracy_score(y_test, y_pred_lr)

print("====================================")
print("Logistic Regression")
print("====================================")
print("Acuratete:", accuracy_lr)
print()
print("Classification report:")
print(classification_report(
    y_test,
    y_pred_lr,
    target_names=label_encoder.classes_
))
print("Matrice de confuzie:")
print(confusion_matrix(y_test, y_pred_lr))
print()


# ============================================================
# 16. Compararea modelelor
# ============================================================

results = pd.DataFrame({
    "Model": [
        "Decision Tree",
        "Random Forest",
        "K-Nearest Neighbors",
        "Logistic Regression"
    ],
    "Accuracy": [
        accuracy_dt,
        accuracy_rf,
        accuracy_knn,
        accuracy_lr
    ]
})

results = results.sort_values(by="Accuracy", ascending=False)

print("====================================")
print("Compararea modelelor")
print("====================================")
print(results)
print()


# ============================================================
# 17. Grafic comparativ pentru acuratete
# ============================================================

plt.figure(figsize=(8, 5))
plt.bar(results["Model"], results["Accuracy"])
plt.title("Compararea acuratetii modelelor")
plt.xlabel("Model")
plt.ylabel("Accuracy")
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()


# ============================================================
# 18. Importanta variabilelor pentru Random Forest
# ============================================================

feature_importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": random_forest.feature_importances_
})

feature_importance = feature_importance.sort_values(
    by="Importance",
    ascending=False
)

print("====================================")
print("Importanta variabilelor - Random Forest")
print("====================================")
print(feature_importance)
print()

plt.figure(figsize=(10, 6))
plt.barh(feature_importance["Feature"], feature_importance["Importance"])
plt.title("Importanta variabilelor in modelul Random Forest")
plt.xlabel("Importanta")
plt.ylabel("Variabila")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()


# ============================================================
# 19. Salvarea rezultatelor
# ============================================================

results.to_csv("data/model_results.csv", index=False)
feature_importance.to_csv("data/feature_importance.csv", index=False)

print("Rezultatele au fost salvate in:")
print("- data/model_results.csv")
print("- data/feature_importance.csv")