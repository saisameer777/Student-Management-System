class StudentManager:
    def __init__(self):
        self.students = {}

    def add_student(self):
        roll = input("Roll Number: ")
        name = input("Student Name: ")
        self.students[roll] = name
        print("Student Added Successfully!")

    def view_students(self):
        if not self.students:
            print("No Students Found")
            return

        print("\nStudent Records")
        for roll, name in self.students.items():
            print(f"{roll} : {name}")

    def delete_student(self):
        roll = input("Enter Roll Number: ")

        if roll in self.students:
            del self.students[roll]
            print("Student Deleted Successfully!")
        else:
            print("Student Not Found")

manager = StudentManager()

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Delete Student")
    print("4. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        manager.add_student()
    elif choice == "2":
        manager.view_students()
    elif choice == "3":
        manager.delete_student()
    elif choice == "4":
        break
    else:
        print("Invalid Choice")
