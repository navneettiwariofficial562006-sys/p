# EXPERIMENT 7 (A): File Handling — read(), write(), append() with .txt
# ----------- WRITE to TXT -----------
def write_txt():
    data = input("Enter data to write in text file: ")
    with open("student.txt", "w") as f:
        f.write(data)
    print("✔ Data written to student.txt")


# ----------- APPEND to TXT -----------
def append_txt():
    data = input("Enter data to append in text file: ")
    with open("student.txt", "a") as f:
        f.write("\n" + data)
    print("✔ Data appended to student.txt")


# ----------- READ TXT -----------
def read_txt():
    try:
        with open("student.txt", "r") as f:
            print("\n--- Content of student.txt ---")
            print(f.read())
    except FileNotFoundError:
        print("File not found!")


# ----------- MENU -----------
while True:
    print("""
    ----- TXT FILE HANDLING -----
    1. Write to TXT
    2. Append to TXT
    3. Read TXT
    4. Exit
    """)

    ch = int(input("Enter your choice: "))

    if ch == 1:
        write_txt()
    elif ch == 2:
        append_txt()
    elif ch == 3:
        read_txt()
    elif ch == 4:
        print("Exiting TXT program...")
        break
    else:
        print("Invalid choice!")

# # ✅ EXPERIMENT 7 (B): CSV Handling — Write & Read CSV with Student Details
# import csv

# # ---------- ADD Student to CSV ----------
def add_student_csv():
    name = input("Enter Student Name: ")
    age = input("Enter Age: ")
    grade = input("Enter Grade: ")

    with open("students.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([name, age, grade])

    print("✔ Student details added to students.csv")


# ---------- READ CSV ----------
def read_student_csv():
    try:
        with open("students.csv", "r") as f:
            reader = csv.reader(f)
            print("\n----- Student Records (CSV) -----")
            for row in reader:
                print(row)
    except FileNotFoundError:
        print(" CSV file not found!")


# ---------- MENU ----------
while True:
    print("""
    ----- CSV FILE HANDLING -----
    1. Add Student to CSV
    2. Read Student CSV
    3. Exit
    """)

    ch = int(input("Enter your choice: "))

    if ch == 1:
        add_student_csv()
    elif ch == 2:
        read_student_csv()
    elif ch == 3:
        print("Exiting CSV program...")
        break
    else:
        print("Invalid choice!")
