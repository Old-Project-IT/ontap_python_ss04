students = []

def add_student(students):
    student_id = input("Nhập mã sinh viên: ").strip().upper()
    name = input("Nhập tên sinh viên: ").strip().title()

    try:
        score = float(input("Nhập điểm: "))

        if score < 0 or score > 10:
            raise ValueError("Điểm phải từ 0 đến 10")

        students.append({
            "id": student_id,
            "name": name,
            "score": score
        })

        print("Thêm sinh viên thành công!")

    except ValueError as e:
        print(f"Lỗi:{e}")


def display_students(students):
    if not students:
        print("Danh sách rỗng!")
        return

    print("===== DANH SÁCH SINH VIÊN =====")
    for student in students:
        print(f"{student.get('id')} - {student.get('name')} - {student.get('score')}")


def find_student(students, student_id):
    for student in students:
        if student["id"] == student_id:
            return student
    return None

def search_student(students):
    student_id = input("Nhập mã sinh viên: ").strip().upper()
    student = find_student(students, student_id)

    if student:
        print(student)
    else:
         print("Không tìm thấy!")

def update_score(students):
    student_id = input("Nhập mã sinh viên: ").strip().upper()

    student = find_student(students, student_id)
    if student is None:
        print("Không tìm thấy sinh viên!")
        return

    try:
        new_score = float(input("Nhập điểm mới: "))

        if new_score < 0 or new_score > 10:
            raise ValueError

        student["score"] = new_score
        print("Cập nhật thành công!")

    except ValueError:
        print("Điểm phải từ 0 đến 10")


def delete_student(students):
    student_id = input("Nhập mã sinh viên cần xóa: ").strip().upper()
    student = find_student(students, student_id)

    if student:
        students.remove(student)
        print("Xóa thành công!")
    else:
        print("Không tìm thấy sinh viên!")


def sort_students(students):
    students.sort(key=lambda x: x["score"])
    print("Đã sắp xếp theo điểm tăng dần!")


def calculate_average(students):
    if not students:
        print("Danh sách rỗng!")
        return 

    total = 0
    for student in students:
        total += student["score"]

    average =  total / len(students)

    print(f"Điểm trung bình: {average:.2f}")

def show_menu():
    print("""
===== STUDENT MANAGEMENT =====
1. Thêm sinh viên
2. Hiển thị danh sách
3. Tìm sinh viên theo mã
4. Cập nhật điểm
5. Xóa sinh viên
6. Sắp xếp theo điểm tăng dần
7. Tính điểm trung bình
0. Thoát
          
""")


def main():
    while True:

        show_menu()
        choice = input("Nhập lựa chọn của bạn: ")

        match choice:
            case "1":
                add_student(students)
            case "2":
                display_students(students)
            case "3":
                search_student(students)
            case "4":
                update_score(students)
            case "5":
                delete_student(students)
            case "6":
                sort_students(students)
            case "7":
                calculate_average(students)
            case "0":
                print("Thoát chương trình!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")


main()