groupmates = [
{
"name": "Александр",
"surname": "Иванов",
"exams": ["Информатика", "ЭЭиС", "Web"],
"marks": [4, 3, 5]
},
{
"name": "Иван",
"surname": "Петров",
"exams": ["История", "АиГ", "КТП"],
"marks": [4, 4, 4]
},
{
"name": "Кирилл",
"surname": "Смирнов",
"exams": ["Философия", "ИС", "КТП"],
"marks": [5, 5, 5]
}
]

def print_students(students):
    for student in students:
        print(student["name"], student["surname"], student["marks"])

def filter_by_avg(students, min_avg):
    result = []
    for student in students:
        if sum(student["marks"]) / len(student["marks"]) > min_avg:
            result.append(student)
    return result

min_avg = float(input("Минимальный средний балл: "))
good = filter_by_avg(groupmates, min_avg)
print_students(good)