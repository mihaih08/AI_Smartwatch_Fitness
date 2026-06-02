import pandas as pd
from sklearn.preprocessing import MinMaxScaler


def classify_fitness_score(score):
    if score < 25:
        return "Nivel scazut"
    elif score < 50:
        return "Nivel moderat"
    elif score < 75:
        return "Nivel bun"
    else:
        return "Nivel foarte bun"


def calculate_fitness_score(data):
    fitness_data = data.copy()

    score_columns = [
        "steps",
        "calories",
        "distance",
        "intensity_karvonen"
    ]

    score_columns = [
        col for col in score_columns
        if col in fitness_data.columns
    ]

    print("Coloane folosite pentru Fitness Score:")
    print(score_columns)
    print()

    scaler = MinMaxScaler()

    normalized_values = scaler.fit_transform(
        fitness_data[score_columns]
    )

    normalized_df = pd.DataFrame(
        normalized_values,
        columns=[col + "_norm" for col in score_columns],
        index=fitness_data.index
    )

    fitness_data = pd.concat([fitness_data, normalized_df], axis=1)

    fitness_data["fitness_score"] = (
        fitness_data["steps_norm"] * 0.30 +
        fitness_data["calories_norm"] * 0.25 +
        fitness_data["distance_norm"] * 0.20 +
        fitness_data["intensity_karvonen_norm"] * 0.25
    ) * 100

    fitness_data["fitness_score"] = fitness_data["fitness_score"].round(2)

    fitness_data["fitness_level"] = fitness_data["fitness_score"].apply(
        classify_fitness_score
    )

    print("Fitness Score calculat cu succes.")
    print()

    return fitness_data


def create_fitness_score_table(fitness_data):
    fitness_score_columns = [
        "age",
        "gender",
        "height",
        "weight",
        "steps",
        "heart_rate",
        "calories",
        "distance",
        "intensity_karvonen",
        "device",
        "activity",
        "fitness_score",
        "fitness_level"
    ]

    fitness_score_columns = [
        col for col in fitness_score_columns
        if col in fitness_data.columns
    ]

    fitness_score_table = fitness_data[fitness_score_columns].copy()

    fitness_score_table.insert(
        0,
        "record_id",
        range(1, len(fitness_score_table) + 1)
    )

    return fitness_score_table


def save_fitness_score_tables(
    fitness_score_table,
    output_path,
    sorted_output_path
):
    fitness_score_table.to_csv(output_path, index=False)

    fitness_score_table_sorted = fitness_score_table.sort_values(
        by="fitness_score",
        ascending=False
    )

    fitness_score_table_sorted.to_csv(sorted_output_path, index=False)

    print("Tabel Fitness Score salvat in:")
    print(output_path)
    print()

    print("Tabel Fitness Score sortat salvat in:")
    print(sorted_output_path)
    print()

    print("Primele 20 inregistrari din tabelul Fitness Score:")
    print(fitness_score_table.head(20))
    print()

    print("Top 20 inregistrari dupa Fitness Score:")
    print(fitness_score_table_sorted.head(20))
    print()


def calculate_fitness_score_for_user(steps, calories, distance, intensity_karvonen, data):
    """Calculeaza Fitness Score pentru valorile unui singur utilizator,
    normalizat fata de valorile maxime din dataset."""
    max_steps = data["steps"].max()
    max_calories = data["calories"].max()
    max_distance = data["distance"].max()
    max_intensity = data["intensity_karvonen"].max()

    steps_norm = steps / max_steps if max_steps != 0 else 0
    calories_norm = calories / max_calories if max_calories != 0 else 0
    distance_norm = distance / max_distance if max_distance != 0 else 0
    intensity_norm = intensity_karvonen / max_intensity if max_intensity != 0 else 0

    score = (
        steps_norm * 0.30 +
        calories_norm * 0.25 +
        distance_norm * 0.20 +
        intensity_norm * 0.25
    ) * 100

    score = max(0, min(score, 100))
    score = round(score, 2)
    level = classify_fitness_score(score)

    return score, level