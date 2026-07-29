from pathlib import Path


def export_cleaned_data(df):
    """
    Export cleaned dataset to Excel.
    """

    base_dir = Path(__file__).resolve().parent.parent
    output_folder = base_dir / "output"
    output_folder.mkdir(exist_ok=True)

    output_file = output_folder / "cleaned_students.xlsx"

    df.to_excel(output_file, index=False)

    print("\nCleaned dataset exported successfully!")