import pandas as pd


def classify_heart_rate_zone(intensity):
    if intensity < 0.05:
        return "Efort foarte redus"
    elif intensity < 0.15:
        return "Efort redus"
    elif intensity < 0.30:
        return "Efort moderat"
    elif intensity < 0.60:
        return "Efort ridicat"
    else:
        return "Efort foarte ridicat"


def generate_heart_rate_insight(zone, activity):
    activity = str(activity).lower()

    if "running" in activity:
        if zone in ["Efort ridicat", "Efort foarte ridicat"]:
            return "Activitate de alergare cu efort cardiac ridicat."
        elif zone == "Efort moderat":
            return "Activitate de alergare cu efort cardiac moderat."
        else:
            return "Activitate de alergare, dar cu intensitate cardiaca relativ scazuta in aceasta inregistrare."

    if "walk" in activity:
        if zone in ["Efort moderat", "Efort ridicat", "Efort foarte ridicat"]:
            return "Mers cu raspuns cardiac moderat sau ridicat."
        else:
            return "Mers cu efort cardiac redus."

    if "sitting" in activity or "lying" in activity:
        if zone in ["Efort foarte redus", "Efort redus"]:
            return "Activitate sedentara cu ritm cardiac redus."
        else:
            return "Activitate sedentara, dar cu ritm cardiac mai ridicat decat asteptat."

    return "Raspuns cardiac analizat pe baza intensitatii Karvonen."


def generate_heart_rate_insight_for_user(zone, heart_rate, resting_heart):
    """Varianta pentru interfata utilizator: primeste ritm cardiac si repaus,
    nu activitatea, si returneaza un mesaj descriptiv."""
    difference = heart_rate - resting_heart

    if zone == "Efort foarte redus":
        return f"Ritmul cardiac este apropiat de repaus. Diferenta fata de ritmul de repaus este de aproximativ {difference:.2f} bpm."
    elif zone == "Efort redus":
        return f"Ritmul cardiac indica o activitate usoara. Diferenta fata de repaus este de aproximativ {difference:.2f} bpm."
    elif zone == "Efort moderat":
        return f"Ritmul cardiac indica efort moderat. Diferenta fata de repaus este de aproximativ {difference:.2f} bpm."
    elif zone == "Efort ridicat":
        return f"Ritmul cardiac indica efort fizic ridicat. Diferenta fata de repaus este de aproximativ {difference:.2f} bpm."
    else:
        return f"Ritmul cardiac indica efort foarte intens. Diferenta fata de repaus este de aproximativ {difference:.2f} bpm."


def create_heart_rate_analysis(data):
    heart_data = data.copy()

    if "intensity_karvonen" not in heart_data.columns:
        raise ValueError("Coloana intensity_karvonen nu exista in dataset.")

    heart_data["heart_rate_zone"] = heart_data["intensity_karvonen"].apply(
        classify_heart_rate_zone
    )

    heart_data["heart_rate_insight"] = heart_data.apply(
        lambda row: generate_heart_rate_insight(
            row["heart_rate_zone"],
            row["activity"]
        ),
        axis=1
    )

    columns = [
        "age",
        "gender",
        "device",
        "activity",
        "heart_rate",
        "resting_heart",
        "norm_heart",
        "intensity_karvonen",
        "heart_rate_zone",
        "heart_rate_insight"
    ]

    columns = [
        col for col in columns
        if col in heart_data.columns
    ]

    heart_table = heart_data[columns].copy()

    heart_table.insert(
        0,
        "record_id",
        range(1, len(heart_table) + 1)
    )

    return heart_table


def create_heart_rate_summary_by_activity(heart_table):
    summary = (
        heart_table
        .groupby("activity")
        .agg(
            avg_heart_rate=("heart_rate", "mean"),
            avg_resting_heart=("resting_heart", "mean"),
            avg_norm_heart=("norm_heart", "mean"),
            avg_intensity_karvonen=("intensity_karvonen", "mean"),
            records=("record_id", "count")
        )
        .reset_index()
    )

    summary = summary.sort_values(
        by="avg_intensity_karvonen",
        ascending=False
    )

    return summary


def create_heart_rate_summary_by_device(heart_table):
    summary = (
        heart_table
        .groupby("device")
        .agg(
            avg_heart_rate=("heart_rate", "mean"),
            avg_resting_heart=("resting_heart", "mean"),
            avg_norm_heart=("norm_heart", "mean"),
            avg_intensity_karvonen=("intensity_karvonen", "mean"),
            records=("record_id", "count")
        )
        .reset_index()
    )

    summary = summary.sort_values(
        by="avg_intensity_karvonen",
        ascending=False
    )

    return summary


def save_heart_rate_outputs(
    heart_table,
    summary_by_activity,
    summary_by_device,
    output_heart_table,
    output_by_activity,
    output_by_device
):
    heart_table.to_csv(output_heart_table, index=False)
    summary_by_activity.to_csv(output_by_activity, index=False)
    summary_by_device.to_csv(output_by_device, index=False)

    print("Tabel analiza ritm cardiac salvat in:")
    print(output_heart_table)
    print()

    print("Rezumat ritm cardiac pe activitate salvat in:")
    print(output_by_activity)
    print()

    print("Rezumat ritm cardiac pe dispozitiv salvat in:")
    print(output_by_device)
    print()

    print("Primele 20 inregistrari din analiza ritmului cardiac:")
    print(heart_table.head(20))
    print()

    print("Rezumat ritm cardiac pe activitate:")
    print(summary_by_activity)
    print()

    print("Rezumat ritm cardiac pe dispozitiv:")
    print(summary_by_device)
    print()