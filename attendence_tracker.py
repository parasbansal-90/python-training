# Sample attendance data
# 1 = Present, 0 = Absent
attendance = {
    "Alice": [1, 1, 0, 1, 1, 1, 0, 1],   # 2 absences
    "Bob":   [1, 0, 0, 0, 1, 0, 0, 0],   # 6 absences
    "Charlie": [1, 1, 1, 1, 1, 1, 1, 1], # Perfect attendance
    "David": [0, 0, 1, 0, 0, 1, 0, 0]    # multiple absences
}

# 1️⃣ Calculate attendance percentage
attendance_percent = {}
for student, days in attendance.items():
    total_days = len(days)
    present_days = sum(days)
    percent = (present_days / total_days) * 100
    attendance_percent[student] = percent

# 2️⃣ Identify students below 75%
low_attendance = [student for student, percent in attendance_percent.items() if percent < 75]

# 3️⃣ Flag consecutive absences (2 or more 0s in a row)
attendance_warning = {}
for student, days in attendance.items():
    warning = False
    for i in range(len(days) - 1):
        if days[i] == 0 and days[i+1] == 0:
            warning = True
            break
    attendance_warning[student] = warning

# 4️⃣ Display results
print("📊 Attendance Percentages:")
for student, percent in attendance_percent.items():
    print(f"{student}: {percent:.2f}%")

print("\n⚠️ Students below 75% attendance:")
for student in low_attendance:
    print(student)

print("\n🚨 Warning for consecutive absences:")
for student, warning in attendance_warning.items():
    print(f"{student}: {'Warning!' if warning else 'OK'}")