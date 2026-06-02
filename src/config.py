from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "aw_fb_data.csv"

OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_CLEAN_DATA = OUTPUT_DIR / "aw_fb_clean.csv"
OUTPUT_FITNESS_SCORE = OUTPUT_DIR / "fitness_score_table.csv"
OUTPUT_FITNESS_SCORE_SORTED = OUTPUT_DIR / "fitness_score_table_sorted.csv"
OUTPUT_MODEL_RESULTS = OUTPUT_DIR / "model_results.csv"
OUTPUT_FEATURE_IMPORTANCE = OUTPUT_DIR / "feature_importance.csv"
OUTPUT_FINAL_TABLE = OUTPUT_DIR / "final_predictions_with_fitness_score.csv"
OUTPUT_HEART_RATE_ANALYSIS = OUTPUT_DIR / "heart_rate_analysis.csv"
OUTPUT_HEART_RATE_BY_ACTIVITY = OUTPUT_DIR / "heart_rate_by_activity.csv"
OUTPUT_HEART_RATE_BY_DEVICE = OUTPUT_DIR / "heart_rate_by_device.csv"