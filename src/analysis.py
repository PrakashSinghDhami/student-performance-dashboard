# ============================================
# analysis.py
# Student Performance Dashboard
# ============================================


def dataset_info(df):
    print("\n===== DATASET INFORMATION =====")
    df.info()


def dataset_shape(df):
    print("\n===== DATASET SHAPE =====")
    print(df.shape)


def basic_statistics(df):
    print("\n===== BASIC STATISTICS =====")
    print(df.describe())


def missing_values(df):
    print("\n===== MISSING VALUES =====")
    print(df.isnull().sum())


def highest_marks(df):
    print("\n===== HIGHEST MARKS =====")
    print(df[df["Marks"] == df["Marks"].max()])


def lowest_marks(df):
    print("\n===== LOWEST MARKS =====")
    print(df[df["Marks"] == df["Marks"].min()])


def average_marks(df):
    print("\n===== AVERAGE MARKS =====")
    print(df["Marks"].mean())


def department_wise_average(df):
    print("\n===== DEPARTMENT WISE AVERAGE =====")
    print(df.groupby("Department")["Marks"].mean())


def total_students(df):
    print("\n===== TOTAL STUDENTS =====")
    print(len(df))


def department_count(df):
    print("\n===== STUDENTS PER DEPARTMENT =====")
    print(df["Department"].value_counts())


def unique_departments(df):
    print("\n===== UNIQUE DEPARTMENTS =====")
    print(df["Department"].unique())


def total_departments(df):
    print("\n===== TOTAL DEPARTMENTS =====")
    print(df["Department"].nunique())


def correlation(df):
    print("\n===== CORRELATION MATRIX =====")
    print(df.corr(numeric_only=True))