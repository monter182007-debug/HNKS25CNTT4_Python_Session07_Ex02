# Sua code
# Du lieu ban dau
transaction = "  nGuyEn vaN a | PYTHON-01 | 25000000 | paid  "
#  Tach du lieu bang dau "|"
parts = transaction.split("|")
# Chuan hoa du lieu
student_name = parts[0].strip().title()
course_code = parts[1].strip().upper()
amount = int(parts[2].strip()) 
status = parts[3].strip().upper()

#  In du lieu
print(f"Hoc vien: {student_name}")
print(f"Khoa hoc: {course_code}")
print(f"So tien: {amount:,} VND")
print(f"Trang thai: {status}")