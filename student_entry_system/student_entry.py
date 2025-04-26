# Student Marks Entry System in Python using Exception Handling
print("-----Student Marks Entry System-----")
def StudentDetails():
    name = str(input("Enter Student Name: "))
    try:
        marks = int(input("Enter Student Marks: "))
        if marks < 0 or marks > 100:
            raise ValueError("Enter marks in range of 0 to 100!")
    except ValueError as e:
        print(e)
    else:
        stud_record = {'name': name, 'marks': marks}
        print("1. Display Student Details\n2. Exit")
        choice = int(input("Enter a choice: "))
        if choice == 1:
            print("Student Details: ")
            print(stud_record)
            print("\nDo you want to keep adding student details? (y/n): ")
            choice2 = str(input("Enter your choice: "))
            if choice2 == 'y':
                StudentDetails()
        else:
            pass
    finally:
        print("Program executed successfully.")

def main():
    StudentDetails()

main()