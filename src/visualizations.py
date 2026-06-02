import matplotlib.pyplot as plt


def plot_predicted_activity_percentages(final_table):
    activity_percentages = (
        final_table["predicted_activity"]
        .value_counts(normalize=True)
        .mul(100)
        .round(2)
        .sort_values(ascending=False)
    )

    print("Procent activitati prezise de model:")
    print(activity_percentages)
    print()

    plt.figure(figsize=(10, 6))
    activity_percentages.plot(kind="bar")

    plt.title("Procentul activitatilor prezise de model")
    plt.xlabel("Activitate prezisa")
    plt.ylabel("Procent (%)")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.show()