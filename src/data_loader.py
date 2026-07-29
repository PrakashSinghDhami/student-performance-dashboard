import pandas as pd
from pathlib import Path


def load_data(file_name):
    """
    Load Excel dataset from the data folder.
    """

    try:
        base_dir = Path(__file__).resolve().parent.parent
        file_path = base_dir / "data" / file_name

        df = pd.read_excel(file_path)
        return df

    except Exception as e:
        print(f"Error loading dataset: {e}")
        return None