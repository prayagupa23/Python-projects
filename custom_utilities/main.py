import calculator,text_formatter,password_generator
def main():
    print("-----------Custom Utilities----------")
    print("1. Calculator\n2. Text Formatter\n3. Password Generator")
    choice= int(input("Enter your choice: "))
    match choice:
        case 1:
            n1= int(input("Enter 1st number: "))
            n2= int(input("Enter 2nd number: "))
            print("Calculator operations: ")
            print("Addition: ",calculator.add(n1,n2))
            print("Subtraction: ",calculator.sub(n1,n2))
            print("Multiplication: ",calculator.mul(n1,n2))
            print("Division: ",calculator.div(n1,n2))
        case 2:
            print("Text Formatter: ")
            str1= str(input("Enter a string: "))
            print("Uppercase: ",text_formatter.toUpper(str1))
            print("Lowercase: ",text_formatter.toLower(str1))
            print("Title: ",text_formatter.toTitle(str1))
            print("Remove whitespaces if any: ",text_formatter.trimSpace(str1))
        case 3:
            print("Password Generator: ")
            print("Here is your custom generated password: ", password_generator.generate_password())
        case _:
                print("Invalid choice! Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()
    