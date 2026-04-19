import csv
import random
from datetime import datetime
from faker import Faker

fake = Faker(locale='uk_UA')

# Чоловічі по батькові
male_patronymics = [
    "Іванович", "Петрович", "Олександрович", "Сергійович", "Миколайович",
    "Володимирович", "Андрійович", "Юрійович", "Олегович", "Васильович",
    "Дмитрович", "Романович", "Богданович", "Тарасович", "Євгенович",
    "Ігорович", "Максимович", "Павлович", "Григорович", "Степанович"
]

# Жіночі по батькові
female_patronymics = [
    "Іванівна", "Петрівна", "Олександрівна", "Сергіївна", "Миколаївна",
    "Володимирівна", "Андріївна", "Юріївна", "Олегівна", "Василівна",
    "Дмитрівна", "Романівна", "Богданівна", "Тарасівна", "Євгенівна",
    "Ігорівна", "Максимівна", "Павлівна", "Григорівна", "Степанівна"
]

def generate_birthdate():
    year = random.randint(1946, 2011)
    month = random.randint(1, 12)
    day = random.randint(1, 28)
    return datetime(year, month, day).strftime("%Y-%m-%d")

def main():
    total = 500
    male_count = int(total * 0.6)
    female_count = total - male_count

    employees = []

    # Чоловіки
    for i in range(male_count):
        employees.append({
            "gender": "Чоловік",
            "last_name": fake.last_name_male(),
            "first_name": fake.first_name_male(),
            "patronymic": random.choice(male_patronymics),
            "birthdate": generate_birthdate()
        })

    # Жінки
    for i in range(female_count):
        employees.append({
            "gender": "Жінка",
            "last_name": fake.last_name_female(),
            "first_name": fake.first_name_female(),
            "patronymic": random.choice(female_patronymics),
            "birthdate": generate_birthdate()
        })

    random.shuffle(employees)

    with open("employees.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["№", "Прізвище", "Ім’я", "По батькові", "Стать", "Дата народження"])

        for i, emp in enumerate(employees, start=1):
            writer.writerow([
                i,
                emp["last_name"],
                emp["first_name"],
                emp["patronymic"],
                emp["gender"],
                emp["birthdate"]
            ])

    print("Ok - CSV файл створено")

if __name__ == "__main__":
    main()