def clean_dataset(data):
    clean_data = data.copy()

    clean_data = clean_data.drop(
        columns=["Unnamed: 0", "X1"],
        errors="ignore"
    )

    clean_data = clean_data.rename(columns={
        "hear_rate": "heart_rate",
        "entropy_setps": "entropy_steps"
    })

    clean_data = clean_data.dropna()

    print("Curatare initiala finalizata.")
    print("Dimensiune dupa curatare:", clean_data.shape)
    print()

    print("Coloane disponibile:")
    print(clean_data.columns.tolist())
    print()

    return clean_data


def analyze_data_quality(data):
    print("Valori lipsa:")
    print(data.isnull().sum())
    print()

    print("Duplicate:")
    print(data.duplicated().sum())
    print()

    if "device" in data.columns:
        print("Distributie dispozitive:")
        print(data["device"].value_counts())
        print()

    if "activity" in data.columns:
        print("Distributie activitati:")
        print(data["activity"].value_counts())
        print()