# ===== STUDENT MANAGEMENT =====

student_list = []  # danh sách học sinh toàn cục

def add_student():
    print("\n--- Add Student ---")
    name = input("Enter name: ")
    age = int(input("Enter age: "))
    score = float(input("Enter score: "))
    student_list.append({"name": name, "age": age, "score": score})
    print("Added: " + name)

def display():
    print("\n--- Student List ---")
    if len(student_list) == 0:
        print("List is empty!")
        return
    for i in range(len(student_list)):
        s = student_list[i]
        print(str(i + 1) + ". " + s["name"] + " | Age: " + str(s["age"]) + " | Score: " + str(s["score"]))

def delete_student():
    display()
    if len(student_list) == 0:
        return
    number = int(input("Enter number to delete: "))
    if number < 1 or number > len(student_list):
        print("Invalid number!")
        return
    name = student_list.pop(number - 1)["name"]
    print("Deleted: " + name)

def edit_student():
    display()
    if len(student_list) == 0:
        return
    number = int(input("Enter number to edit: "))
    if number < 1 or number > len(student_list):
        print("Invalid number!")
        return
    s = student_list[number - 1]
    new_name = input("New name (" + s["name"] + "): ")
    if new_name != "":
        s["name"] = new_name
    new_age = input("New age (" + str(s["age"]) + "): ")
    if new_age != "":
        s["age"] = int(new_age)
    new_score = input("New score (" + str(s["score"]) + "): ")
    if new_score != "":
        s["score"] = float(new_score)
    print("Updated!")

def search():
    keyword = input("Enter name to search: ")
    results = []
    for s in student_list:
        if keyword.lower() in s["name"].lower():
            results.append(s)
    if len(results) == 0:
        print("Not found!")
    else:
        for s in results:
            print("- " + s["name"] + " | Age: " + str(s["age"]) + " | Score: " + str(s["score"]))

def calculate_average():
    if len(student_list) == 0:
        print("List is empty!")
        return
    total = 0
    for s in student_list:
        total = total + s["score"]
    average = total / len(student_list)
    print("Average score: " + str(round(average, 2)))

# ===== MAIN MENU =====
while True:
    print("\n===== STUDENT MANAGEMENT =====")
    print("1. Add student")
    print("2. Delete student")
    print("3. Edit student")
    print("4. Display list")
    print("5. Search student")
    print("6. Calculate average score")
    print("0. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        delete_student()
    elif choice == "3":
        edit_student()
    elif choice == "4":
        display()
    elif choice == "5":
        search()
    elif choice == "6":
        calculate_average()
    elif choice == "0":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")