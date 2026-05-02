import json


students = {
    "Макаревич": ["Нікіта", "Дмитрович", 2006],
    "Остапенко": ["Петро", "Петрович", 1999],
    "Сидоренко": ["Олена", "Миколаївна", 2001],
    "Коваленко": ["Андрій", "Сергійович", 1998],
    "Шевченко": ["Марія", "Ігорівна", 2002],
    "Бондаренко": ["Олег", "Васильович", 1997],
    "Змій": ["Наталія", "Олександрівна", 2000],
    "Кравченко": ["Дмитро", "Юрійович", 1999],
    "Щур": ["Світлана", "Петрівна", 2001],
    "Дятел": ["Віктор", "Анатолійович", 1998]
}

with open("students.json", "w", encoding="utf-8") as f:
    json.dump(students, f, ensure_ascii=False, indent=4)

print("Дані записано у файл students.json")

with open("students.json", "r", encoding="utf-8") as f:
    loaded_students = json.load(f)


print("\n🔹 Зчитані дані:\n")

for surname, data in loaded_students.items():
    name, patronymic, year = data
    print(f"{surname} {name} {patronymic}, {year} р.н.")