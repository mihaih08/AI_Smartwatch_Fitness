def create_final_predictions_table(
    fitness_data,
    X_test,
    y_test,
    random_forest_model,
    label_encoder
):
    y_pred = random_forest_model.predict(X_test)

    actual_labels = label_encoder.inverse_transform(y_test)
    predicted_labels = label_encoder.inverse_transform(y_pred)

    final_table = fitness_data.loc[X_test.index].copy()

    final_table["actual_activity"] = actual_labels
    final_table["predicted_activity"] = predicted_labels

    final_table["prediction_correct"] = (
        final_table["actual_activity"] == final_table["predicted_activity"]
    )

    final_table["prediction_status"] = final_table["prediction_correct"].apply(
        lambda value: "Corect" if value else "Gresit"
    )

    columns_for_final_table = [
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
        "actual_activity",
        "predicted_activity",
        "prediction_status",
        "fitness_score",
        "fitness_level"
    ]

    columns_for_final_table = [
        column for column in columns_for_final_table
        if column in final_table.columns
    ]

    final_table = final_table[columns_for_final_table].copy()

    final_table.insert(
        0,
        "record_id",
        range(1, len(final_table) + 1)
    )

    return final_table


def save_final_predictions_table(final_table, output_path):
    final_table.to_csv(output_path, index=False)

    print("Tabelul final cu predictii si Fitness Score a fost salvat in:")
    print(output_path)
    print()

    print("Primele 20 de inregistrari din tabelul final:")
    print(final_table.head(20))
    print()

    print("Distributia predictiilor corecte/gresite:")
    print(final_table["prediction_status"].value_counts())
    print()