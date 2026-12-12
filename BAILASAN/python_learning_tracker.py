
# ==========================================
# PYTHON LEARNING TRACKER
# ==========================================

members = []


# Add Member Function
def add_member():

    member = {}

    # Name validation
    while True:
        name = input("Enter name: ").strip()

        if name:
            member["name"] = name
            break

        print("Name cannot be empty.")

    # Age validation
    while True:
        try:
            age = int(input("Enter age: "))

            if age > 0:
                member["age"] = age
                break

            print("Age must be greater than zero.")

        except ValueError:
            print("Please enter a valid number.")

    # Learning field
    while True:
        field = input("Enter learning field: ").strip()

        if field:
            member["field"] = field
            break

        print("Field cannot be empty.")

    # Python confidence validation
    while True:
        try:
            confidence = int(input("Python confidence (0-100): "))

            if 0 <= confidence <= 100:
                member["confidence"] = confidence
                break

            print("Score must be between 0 and 100.")

        except ValueError:
            print("Please enter a valid number.")

    # Learning topics
    member["topics"] = []

    for i in range(3):

        while True:
            topic = input(f"Topic {i+1}: ").strip()

            if topic:
                member["topics"].append(topic)
                break

            print("Topic cannot be empty.")

    members.append(member)

    print("\nMember added successfully!")


# Evaluation Function
def evaluate_member(score):

    if score >= 80:
        return "Great progress!"

    elif score >= 50:
        return "Good start, keep practicing!"

    else:
        return "Keep learning, you will improve!"


# View Members Function
def view_members():

    if not members:
        print("No members found.")
        return

    print("\n===== MEMBERS LIST =====")

    for index, member in enumerate(members, start=1):

        print(f"\n--- Member {index} ---")
        print("Name:", member["name"])
        print("Age:", member["age"])
        print("Field:", member["field"])
        print("Python confidence:", member["confidence"])

        print("Topics:")

        for topic in member["topics"]:
            print("-", topic)

        print("Evaluation:", evaluate_member(member["confidence"]))


# Save Report Function
def save_report():

    if not members:
        print("No members to save.")
        return

    try:
        with open("learning_report.txt", "w", encoding="utf-8") as file:

            file.write("===== PYTHON LEARNING TRACKER REPORT =====\n")

            for index, member in enumerate(members, start=1):

                file.write(f"\n--- Member {index} ---\n")
                file.write(f"Name: {member['name']}\n")
                file.write(f"Age: {member['age']}\n")
                file.write(f"Field: {member['field']}\n")
                file.write(f"Python confidence: {member['confidence']}\n")

                file.write("Topics:\n")

                for topic in member["topics"]:
                    file.write(f"- {topic}\n")

                evaluation = evaluate_member(member["confidence"])
                file.write(f"Evaluation: {evaluation}\n")

        print("Report saved: learning_report.txt")

    except OSError:
        print("Error: Unable to save the report.")


# Main Menu
def main():

    while True:

        print("\n===== PYTHON LEARNING TRACKER =====")
        print("1. Add member")
        print("2. View members")
        print("3. Save report")
        print("4. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_member()

        elif choice == "2":
            view_members()

        elif choice == "3":
            save_report()

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please choose from 1 to 4.")


# Run Program
if __name__ == "__main__":
    main()
