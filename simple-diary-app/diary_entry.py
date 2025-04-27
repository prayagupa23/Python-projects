# simple diary entry app using file handling
import os

def diary_entry():
    while True:  
        print("\nEnter your choice: ")
        print("1. Write an entry\n2. Read entries\n3. Exit")
        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid input! Please enter a number.")
            continue

        match(choice):
            case 1:
                user_entry = str(input("Enter content to be written into the diary: "))
                user_entry_genre = str(input("Enter entry category: "))
                with open('simple-diary-app/diary.txt', 'a') as f:
                    f.write(f"\n{user_entry_genre} : {user_entry}")
                user_choice = str(input("Do you wish to display the contents of your diary? (y/n): "))
                if user_choice == 'y':
                    with open('simple-diary-app/diary.txt','r') as f:
                        diary_contents=f.read()
                    print(diary_contents)
                else:
                    print("Thank You.")
            case 2:
                with open('simple-diary-app/diary.txt', 'r') as f:
                    diary_contents= f.read()
                print(diary_contents)
            case 3:
                print("Exiting Diary. Goodbye!")
                break
            case _:
                print("Enter a valid choice!")
                pass

def main():
    if not os.path.exists('simple-diary-app/diary.txt'):
        with open('simple-diary-app/diary.txt','w') as f:
            f.write("-----Your Diary-----")
    diary_entry()

main()