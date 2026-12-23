members = []

while True:
    print("PYTHON LEARNING TRACKER")

    print("1. Add member")
    print("2. View members")
    print("3. Save report")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Name: ")
        try:
            age = int(input("Age: "))
        except ValueError:
            print("Please enter a valid age.")
            continue
            field = input("Learning field: ")
        confidence = int(input("Python confidence (0-100): "))

        while confidence < 0 or confidence > 100:
            print("Invalid confidence. Enter a number between 0 and 100.")
            confidence = int(input("Python confidence (0-100): "))

        topic1 = input("Topic 1: ")
        topic2 = input("Topic 2: ")
        topic3 = input("Topic 3: ")

        if confidence >= 80:
            evaluation = "Excellent"
            message = "Great job! Keep learning"
        elif confidence >= 50:
            evaluation = "Good"
            message = "You are doing well. Keep practicing"
        else:
            evaluation = "Needs improvement"
            message = "Keep practicing. You can do it!"

        member = [name, age, field, confidence,
                  topic1, topic2, topic3, evaluation]

        members.append(member)

        print("Member added successfully")
        print("Evaluation:", evaluation)
        print(message)

    elif choice == "2":
        if len(members) == 0:
            print("No members found")
        else:
            for member in members:
                print("Name:", member[0])
                print("Age:", member[1])
                print("Learning field:", member[2])
                print("Python confidence:", member[3])
                print("Evaluation:", member[7])
                print("Topics:", member[4], member[5], member[6])

    elif choice == "3":
        with open("learning_report.txt", "w") as file:
            for member in members:
                file.write("Name: " + member[0] + "\n")
                file.write("Age: " + str(member[1]) + "\n")
                file.write("Learning field: " + member[2] + "\n")
                file.write("Python confidence: " + str(member[3]) + "\n")
                file.write("Evaluation: " + member[7] + "\n")
                file.write("\n")

        print("Report saved successfully.")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid option. Please try again.")
