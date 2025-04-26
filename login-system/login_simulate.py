# a login system simulator using exception handling

# default username and password
username = 'Prayag'
password = 'abc@123'

count = 0

print("-----Login System Simulator-----")

def login():
    try:
        user_choice = str(input("Enter an username: "))
        pass_choice = str(input("Enter a password: "))

        if (user_choice == "") and (pass_choice == ""):
            print("Empty field! Try again")
            print("Do you want to try again? (y/n)")
            choice = str(input("Enter your choice: (y/n) "))
            if choice == 'y':
                login()
            else:
                pass
        else:
            if (username == user_choice) and (password == pass_choice):
                print("Login Successful!")
            else:
                global count
                count += 1
                if count < 3:
                    print("Wrong Credentials. Try again!")
                    login()
                else:
                    print("You have exceeded the login limits. Try again later!")
    except ValueError:
        print("Invalid input!")

def main():
    login()

main()