from pathlib import Path


def generate_report(df):
    base_dir = Path(__file__).resolve().parent.parent
    report_folder = base_dir / "output"
    report_folder.mkdir(exist_ok=True)

    report_file = report_folder / "report.txt"

    with open(report_file, "w") as file:

        file.write("===== STUDENT PERFORMANCE REPORT =====\n\n")

        file.write(f"Total Students : {len(df)}\n")
        file.write(f"Highest Marks  : {df['Marks'].max()}\n")
        file.write(f"Lowest Marks   : {df['Marks'].min()}\n")
        file.write(f"Average Marks  : {df['Marks'].mean():.2f}\n\n")

        file.write("Department Wise Average\n")
        file.write("------------------------\n")
        file.write(str(df.groupby("Department")["Marks"].mean()))

    print("\nReport Generated Successfully!")