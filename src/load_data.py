import pandas as pd


def load_dataset(file_path):
    data = pd.read_csv(file_path)

    print("Dataset incarcat cu succes.")
    print("Dimensiune dataset:", data.shape)
    print()

    return data