studentdb = {}
def AddStudent():
    while True:
        name = str(input("Enter Student Name:")).strip()
        if name in studentdb:
            print("Name Already Exists.")

        while True:
            try:
                score = int(input("Enter Score: "))
                break
            except ValueError:
                print("Score must be a number.")

        studentdb[name] = score
        with open("students.txt", "a") as f:
            f.write(f"{name},{score}\n")
        again = input("Add another name? Y/N: ").lower()
        if again == "n":
            break
        elif again != "y":
            print("Invalid choice, returning to menu.")
            break
def ViewStudent():
    if not studentdb:
        print("No students yet.")
        return
    print(studentdb)
def HighestLowest():
    highest_key, lowest_key = 0
    highest_key = max(studentdb, key=studentdb.get)
    lowest_key = min(studentdb, key=studentdb.get)

    print("Highest:", highest_key, studentdb[highest_key])
    print("Lowest:", lowest_key, studentdb[lowest_key])

def LoadStudents():
    try:
        with open("students.txt", "r") as f:
            for line in f:
                name, score = line.strip().split(",")
                studentdb[name] = score
    except FileNotFoundError:
        print("File Not Found")

while True:
    LoadStudents()
    x = int(input("""1. Add Student
2. View All Students
3. Show Highest and Lowest Scorer
4. Exit
Enter your choice: """))
    if x == 1:      
        AddStudent()                
    elif x == 2:
        ViewStudent()
    elif x == 3:
        HighestLowest()
    elif x == 4:
        break