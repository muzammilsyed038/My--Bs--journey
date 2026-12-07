"""
Student Management System (Python OOP)
Part of My BS Journey
"""

DATA_FILE = "students.txt"
PASS_PERCENTAGE = 40


class Student:
    """Ek student ka data aur uske methods."""

    def __init__(self, student_id, name, marks):
        self.student_id = student_id
        self.name = name
        self.marks = marks  # list of floats

    def total(self):
        return sum(self.marks)

    def average(self):
        return self.total() / len(self.marks) if self.marks else 0

    def result(self):
        return "Pass" if self.average() >= PASS_PERCENTAGE else "Fail"

    def display(self):
        print("-" * 40)
        print(f"ID      : {self.student_id}")
        print(f"Name    : {self.name}")
        print(f"Marks   : {', '.join(str(m) for m in self.marks)}")
        print(f"Total   : {self.total():.2f}")
        print(f"Average : {self.average():.2f}")
        print(f"Result  : {self.result()}")

    def to_line(self):
        marks = ",".join(str(m) for m in self.marks)
        return f"{self.student_id}|{self.name}|{marks}"


class StudentManagement:
    """Saare students ko manage karne wali class."""

    def __init__(self):
        self.students = []

    @staticmethod
    def read_marks():
        while True:
            raw = input("Enter marks (comma separated, e.g. 80,70,90): ")
            try:
                marks = [float(m) for m in raw.split(",")]
                if all(0 <= m <= 100 for m in marks):
                    return marks
                print("Marks 0 se 100 ke darmiyan hone chahiye.")
            except ValueError:
                print("Invalid marks! Sirf numbers likhein.")

    def find_student(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                return student
        return None

    def add_student(self):
        student_id = input("Enter Student ID: ").strip()
        if self.find_student(student_id):
            print("Is ID ka student pehle se maujood hai!")
            return
        name = input("Enter Name: ").strip()
        marks = self.read_marks()
        self.students.append(Student(student_id, name, marks))
        print("Student add ho gaya.")

    def view_students(self):
        if not self.students:
            print("Koi student record nahi mila.")
            return
        for student in self.students:
            student.display()

    def search_student(self, student_id):
        student = self.find_student(student_id)
        if student:
            student.display()
        else:
            print("Student nahi mila.")

    def update_student(self):
        student_id = input("Enter Student ID to update: ").strip()
        student = self.find_student(student_id)
        if not student:
            print("Student nahi mila.")
            return
        new_name = input(f"New name [{student.name}] (Enter = same): ").strip()
        if new_name:
            student.name = new_name
        if input("Marks update karne hain? (y/n): ").lower() == "y":
            student.marks = self.read_marks()
        print("Student update ho gaya.")

    def delete_student(self):
        student_id = input("Enter Student ID to delete: ").strip()
        student = self.find_student(student_id)
        if student:
            self.students.remove(student)
            print("Student delete ho gaya.")
        else:
            print("Student nahi mila.")

    def save_data(self):
        with open(DATA_FILE, "w") as file:
            for student in self.students:
                file.write(student.to_line() + "\n")
        print("Data save ho gaya.")

    def load_data(self):
        try:
            with open(DATA_FILE, "r") as file:
                for line in file:
                    line = line.strip()
                    if not line:
                        continue
                    student_id, name, marks = line.split("|")
                    marks = [float(m) for m in marks.split(",")]
                    self.students.append(Student(student_id, name, marks))
        except FileNotFoundError:
            pass


def main():
    system = StudentManagement()
    system.load_data()

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Save Data")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            system.add_student()
        elif choice == "2":
            system.view_students()
        elif choice == "3":
            student_id = input("Enter Student ID: ").strip()
            system.search_student(student_id)
        elif choice == "4":
            system.update_student()
        elif choice == "5":
            system.delete_student()
        elif choice == "6":
            system.save_data()
        elif choice == "7":
            system.save_data()
            print("Thank you for using the system!")
            break
        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
