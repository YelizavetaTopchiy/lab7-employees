import os
import pandas as pd
from datetime import datetime

CSV_FILE = "employees.csv"
XLSX_FILE = "employees.xlsx"


def calculate_age(birthdate_str):
    birthdate = datetime.strptime(birthdate_str, "%Y-%m-%d")
    today = datetime.today()
    age = today.year - birthdate.year

    if (today.month, today.day) < (birthdate.month, birthdate.day):
        age -= 1

    return age


def get_age_category(age):
    if age < 18:
        return "younger_18"
    elif 18 <= age <= 45:
        return "18-45"
    elif 46 <= age <= 70:
        return "45-70"
    else:
        return "older_70"


def main():
    if not os.path.exists(CSV_FILE):
        print("Помилка: CSV файл не знайдено")
        return

    try:
        df = pd.read_csv(CSV_FILE, encoding="utf-8")
    except Exception:
        print("Помилка: неможливо відкрити CSV файл")
        return

    try:
        df["Вік"] = df["Дата народження"].apply(calculate_age)

        df_all = df[["№", "Прізвище", "Ім’я", "По батькові", "Дата народження", "Вік"]]

        younger_18 = df_all[df_all["Вік"] < 18]
        age_18_45 = df_all[(df_all["Вік"] >= 18) & (df_all["Вік"] <= 45)]
        age_45_70 = df_all[(df_all["Вік"] >= 46) & (df_all["Вік"] <= 70)]
        older_70 = df_all[df_all["Вік"] > 70]

        with pd.ExcelWriter(XLSX_FILE, engine="openpyxl") as writer:
            df_all.to_excel(writer, sheet_name="all", index=False)
            younger_18.to_excel(writer, sheet_name="younger_18", index=False)
            age_18_45.to_excel(writer, sheet_name="18-45", index=False)
            age_45_70.to_excel(writer, sheet_name="45-70", index=False)
            older_70.to_excel(writer, sheet_name="older_70", index=False)

        print("Ok")

    except Exception:
        print("Помилка: неможливо створити XLSX файл")


if __name__ == "__main__":
    main()