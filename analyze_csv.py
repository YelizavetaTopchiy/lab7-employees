import os
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

CSV_FILE = "employees.csv"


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
        print("Ok")
    except Exception:
        print("Помилка: неможливо відкрити CSV файл")
        return

    df["Вік"] = df["Дата народження"].apply(calculate_age)
    df["Вікова категорія"] = df["Вік"].apply(get_age_category)

    # 1. Стать
    gender_counts = df["Стать"].value_counts()
    print("\nКількість співробітників за статтю:")
    print(gender_counts)

    plt.figure()
    gender_counts.plot(kind="bar")
    plt.title("Кількість співробітників за статтю")
    plt.xlabel("Стать")
    plt.ylabel("Кількість")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig("gender_chart.png")
    plt.close()

    # 2. Вікові категорії
    age_order = ["younger_18", "18-45", "45-70", "older_70"]
    age_counts = df["Вікова категорія"].value_counts().reindex(age_order, fill_value=0)

    print("\nКількість співробітників за віковими категоріями:")
    print(age_counts)

    plt.figure()
    age_counts.plot(kind="bar")
    plt.title("Кількість співробітників за віковими категоріями")
    plt.xlabel("Вікова категорія")
    plt.ylabel("Кількість")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig("age_chart.png")
    plt.close()

    # 3. Стать + вік
    gender_age_counts = df.groupby(["Вікова категорія", "Стать"]).size().unstack(fill_value=0)
    gender_age_counts = gender_age_counts.reindex(age_order, fill_value=0)

    print("\nКількість чоловіків і жінок у кожній віковій категорії:")
    print(gender_age_counts)

    plt.figure()
    gender_age_counts.plot(kind="bar")
    plt.title("Стать у межах вікових категорій")
    plt.xlabel("Вікова категорія")
    plt.ylabel("Кількість")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig("gender_age_chart.png")
    plt.close()


if __name__ == "__main__":
    main()