from src.data_loader import load_data
from src.data_cleaning import clean_dataset
from src.visualization import *
from src.report import generate_report
from src.export import export_cleaned_data
from src.analysis import (
    dataset_info,
    dataset_shape,
    basic_statistics,
    missing_values,
    highest_marks,
    lowest_marks,
    average_marks,
    department_wise_average,
    total_students,
)

df = load_data("students.xlsx")

if df is not None:

    print("===== ORIGINAL DATASET =====")
    print(df)

    df = clean_dataset(df)

    dataset_info(df)
    dataset_shape(df)
    basic_statistics(df)
    missing_values(df)
    highest_marks(df)
    lowest_marks(df)
    average_marks(df)
    department_wise_average(df)
    total_students(df)
    bar_chart(df)
    pie_chart(df)
    histogram(df)
    scatter_plot(df)
    generate_report(df)
    export_cleaned_data(df)
print("\nCharts saved successfully!")

    