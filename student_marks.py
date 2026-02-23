# Sample student marks data
students = {
    "Alice": 95,
    "Bob": 105,       # Invalid mark
    "Charlie": 85,
    "David": -5,      # Invalid mark
    "Eva": 75,
    "Frank": 85
}

# 1️⃣ Remove invalid marks (<0 or >100)
valid_students = {name: mark for name, mark in students.items() if 0 <= mark <= 100}

# 2️⃣ Calculate average
average = sum(valid_students.values()) / len(valid_students)

# 3️⃣ Find topper(s)
max_mark = max(valid_students.values())
toppers = [name for name, mark in valid_students.items() if mark == max_mark]

# 4️⃣ Display grades based on average
if average >= 90:
    grade = "A"
elif average >= 80:
    grade = "B"
elif average >= 70:
    grade = "C"
elif average >= 60:
    grade = "D"
else:
    grade = "F"

# 5️⃣ Display results
print("✅ Valid Student Marks:")
for name, mark in valid_students.items():
    print(f"{name}: {mark}")

print(f"\n📊 Average Marks: {average:.2f}")
print(f"🏆 Topper(s): {', '.join(toppers)}")
print(f"🎓 Grade based on average: {grade}")