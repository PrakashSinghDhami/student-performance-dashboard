import matplotlib.pyplot as plt
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
CHART_FOLDER = BASE_DIR / "output" / "charts"

CHART_FOLDER.mkdir(parents=True, exist_ok=True)


def bar_chart(df):

    plt.figure(figsize=(6,4))

    department_avg = df.groupby("Department")["Marks"].mean()

    department_avg.plot(kind="bar")

    plt.title("Department Wise Average Marks")
    plt.xlabel("Department")
    plt.ylabel("Average Marks")

    plt.tight_layout()

    plt.savefig(CHART_FOLDER / "bar_chart.png")

    plt.close()


def pie_chart(df):

    plt.figure(figsize=(6,6))

    df["Department"].value_counts().plot(kind="pie", autopct="%1.1f%%")

    plt.title("Department Distribution")

    plt.ylabel("")

    plt.tight_layout()

    plt.savefig(CHART_FOLDER / "pie_chart.png")

    plt.close()


def histogram(df):

    plt.figure(figsize=(6,4))

    plt.hist(df["Marks"], bins=5)

    plt.title("Marks Distribution")

    plt.xlabel("Marks")

    plt.ylabel("Frequency")

    plt.tight_layout()

    plt.savefig(CHART_FOLDER / "histogram.png")

    plt.close()


def scatter_plot(df):

    plt.figure(figsize=(6,4))

    plt.scatter(df["StudyHours"], df["Marks"])

    plt.title("Study Hours vs Marks")

    plt.xlabel("Study Hours")

    plt.ylabel("Marks")

    plt.tight_layout()

    plt.savefig(CHART_FOLDER / "scatter_plot.png")

    plt.close()