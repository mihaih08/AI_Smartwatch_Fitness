import os

from visualizations import plot_predicted_activity_percentages

from config import (
    DATA_PATH,
    OUTPUT_DIR,
    OUTPUT_CLEAN_DATA,
    OUTPUT_FITNESS_SCORE,
    OUTPUT_FITNESS_SCORE_SORTED,
    OUTPUT_MODEL_RESULTS,
    OUTPUT_FEATURE_IMPORTANCE,
    OUTPUT_FINAL_TABLE,
    OUTPUT_HEART_RATE_ANALYSIS,
    OUTPUT_HEART_RATE_BY_ACTIVITY,
    OUTPUT_HEART_RATE_BY_DEVICE
)

from load_data import load_dataset
from clean_data import clean_dataset, analyze_data_quality

from fitness_score import (
    calculate_fitness_score,
    create_fitness_score_table,
    save_fitness_score_tables
)

from train_models import (
    prepare_model_data,
    train_and_evaluate_models,
    save_model_outputs
)

from final_output import (
    create_final_predictions_table,
    save_final_predictions_table
)

from heart_rate_analysis import (
    create_heart_rate_analysis,
    create_heart_rate_summary_by_activity,
    create_heart_rate_summary_by_device,
    save_heart_rate_outputs
)


def main():
    print("Programul a pornit.")
    print("Fisier date:", DATA_PATH)
    print("Folder output:", OUTPUT_DIR)
    print()

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    data = load_dataset(DATA_PATH)

    clean_data = clean_dataset(data)

    analyze_data_quality(clean_data)

    clean_data.to_csv(OUTPUT_CLEAN_DATA, index=False)

    print("Dataset curatat salvat in:")
    print(OUTPUT_CLEAN_DATA)
    print()

    fitness_data = calculate_fitness_score(clean_data)

    fitness_score_table = create_fitness_score_table(fitness_data)

    save_fitness_score_tables(
        fitness_score_table,
        OUTPUT_FITNESS_SCORE,
        OUTPUT_FITNESS_SCORE_SORTED
    )

    heart_table = create_heart_rate_analysis(fitness_data)

    heart_summary_by_activity = create_heart_rate_summary_by_activity(
        heart_table
    )

    heart_summary_by_device = create_heart_rate_summary_by_device(
        heart_table
    )

    save_heart_rate_outputs(
        heart_table,
        heart_summary_by_activity,
        heart_summary_by_device,
        OUTPUT_HEART_RATE_ANALYSIS,
        OUTPUT_HEART_RATE_BY_ACTIVITY,
        OUTPUT_HEART_RATE_BY_DEVICE
    )

    (
        X_train,
        X_test,
        X_train_scaled,
        X_test_scaled,
        y_train,
        y_test,
        label_encoder,
        feature_names
    ) = prepare_model_data(clean_data)

    results_df, feature_importance_df, trained_models = train_and_evaluate_models(
        X_train,
        X_test,
        X_train_scaled,
        X_test_scaled,
        y_train,
        y_test,
        label_encoder,
        feature_names
    )

    save_model_outputs(
        results_df,
        feature_importance_df,
        OUTPUT_MODEL_RESULTS,
        OUTPUT_FEATURE_IMPORTANCE
    )

    random_forest_model = trained_models["Random Forest"]

    final_table = create_final_predictions_table(
        fitness_data,
        X_test,
        y_test,
        random_forest_model,
        label_encoder
    )

    save_final_predictions_table(
        final_table,
        OUTPUT_FINAL_TABLE
    )

    plot_predicted_activity_percentages(final_table)

    print("Programul s-a terminat cu succes.")


if __name__ == "__main__":
    main()