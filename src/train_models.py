import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LogisticRegression


def prepare_model_data(data):
    target_column = "activity"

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

    selected_features = [
        col for col in selected_features
        if col in data.columns
    ]

    model_data = data[selected_features + [target_column]].copy()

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

    label_encoder = LabelEncoder()

    model_data["activity_encoded"] = label_encoder.fit_transform(
        model_data["activity"]
    )

    X = model_data.drop(columns=["activity", "activity_encoded"])
    y = model_data["activity_encoded"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    scaler = StandardScaler()

    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    print("Date pregatite pentru modelare.")
    print("X_train:", X_train.shape)
    print("X_test:", X_test.shape)
    print()

    return (
        X_train,
        X_test,
        X_train_scaled,
        X_test_scaled,
        y_train,
        y_test,
        label_encoder,
        X.columns
    )


def train_and_evaluate_models(
    X_train,
    X_test,
    X_train_scaled,
    X_test_scaled,
    y_train,
    y_test,
    label_encoder,
    feature_names
):
    results = []

    models = {
        "Decision Tree": {
            "model": DecisionTreeClassifier(
                random_state=42,
                max_depth=5
            ),
            "train_data": X_train,
            "test_data": X_test
        },
        "Random Forest": {
            "model": RandomForestClassifier(
                n_estimators=100,
                random_state=42,
                max_depth=10
            ),
            "train_data": X_train,
            "test_data": X_test
        },
        "K-Nearest Neighbors": {
            "model": KNeighborsClassifier(
                n_neighbors=5
            ),
            "train_data": X_train_scaled,
            "test_data": X_test_scaled
        },
        "Logistic Regression": {
            "model": LogisticRegression(
                max_iter=1000,
                random_state=42
            ),
            "train_data": X_train_scaled,
            "test_data": X_test_scaled
        }
    }

    trained_models = {}

    for model_name, model_info in models.items():
        model = model_info["model"]
        train_data = model_info["train_data"]
        test_data = model_info["test_data"]

        model.fit(train_data, y_train)

        y_pred = model.predict(test_data)

        accuracy = accuracy_score(y_test, y_pred)

        results.append({
            "Model": model_name,
            "Accuracy": accuracy
        })

        trained_models[model_name] = model

        print("====================================")
        print(model_name)
        print("====================================")
        print("Acuratete:", accuracy)
        print()

        print("Classification report:")
        print(classification_report(
            y_test,
            y_pred,
            target_names=label_encoder.classes_
        ))

        print("Matrice de confuzie:")
        print(confusion_matrix(y_test, y_pred))
        print()

    results_df = pd.DataFrame(results)
    results_df = results_df.sort_values(
        by="Accuracy",
        ascending=False
    )

    feature_importance_df = create_feature_importance_table(
        trained_models["Random Forest"],
        feature_names
    )

    return results_df, feature_importance_df, trained_models


def create_feature_importance_table(random_forest_model, feature_names):
    feature_importance_df = pd.DataFrame({
        "Feature": feature_names,
        "Importance": random_forest_model.feature_importances_
    })

    feature_importance_df = feature_importance_df.sort_values(
        by="Importance",
        ascending=False
    )

    return feature_importance_df


def save_model_outputs(
    results_df,
    feature_importance_df,
    results_path,
    feature_importance_path
):
    results_df.to_csv(results_path, index=False)
    feature_importance_df.to_csv(feature_importance_path, index=False)

    print("Rezultatele modelelor au fost salvate in:")
    print(results_path)
    print()

    print("Importanta variabilelor a fost salvata in:")
    print(feature_importance_path)
    print()

    print("Compararea modelelor:")
    print(results_df)
    print()

    print("Importanta variabilelor Random Forest:")
    print(feature_importance_df)
    print()


def train_model_for_app(data):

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

    selected_features = [
        col for col in selected_features
        if col in data.columns
    ]

    model_data = data[selected_features + ["activity"]].copy()

    model_data = pd.get_dummies(
        model_data,
        columns=["device", "gender"],
        drop_first=True
    )

    label_encoder = LabelEncoder()
    model_data["activity_encoded"] = label_encoder.fit_transform(
        model_data["activity"]
    )

    X = model_data.drop(columns=["activity", "activity_encoded"])
    y = model_data["activity_encoded"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    model = RandomForestClassifier(
        n_estimators=100,
        max_depth=10,
        random_state=42
    )

    model.fit(X_train, y_train)
    accuracy = accuracy_score(y_test, model.predict(X_test))

    return model, label_encoder, X.columns.tolist(), accuracy


def prepare_input_for_model(
    feature_columns,
    age,
    gender,
    height,
    weight,
    steps,
    heart_rate,
    calories,
    distance,
    resting_heart,
    norm_heart,
    intensity_karvonen,
    sd_norm_heart,
    steps_times_distance,
    device
):
    """Construieste un DataFrame cu o singura inregistrare, gata de trimis modelului."""
    input_dict = {
        "steps": steps,
        "heart_rate": heart_rate,
        "calories": calories,
        "distance": distance,
        "resting_heart": resting_heart,
        "norm_heart": norm_heart,
        "intensity_karvonen": intensity_karvonen,
        "sd_norm_heart": sd_norm_heart,
        "steps_times_distance": steps_times_distance,
        "age": age,
        "height": height,
        "weight": weight
    }

    input_df = pd.DataFrame([input_dict])

    for col in feature_columns:
        if col not in input_df.columns:
            input_df[col] = 0

    if "device_fitbit" in feature_columns:
        input_df["device_fitbit"] = 1 if device == "fitbit" else 0

    if "gender_male" in feature_columns:
        input_df["gender_male"] = 1 if gender == "male" else 0

    input_df = input_df[feature_columns]

    return input_df