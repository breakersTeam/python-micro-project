

REPORT_FILE = "learning_report.txt"
MIN_TOPICS = 3


def read_text(prompt):
    """Ask until the user enters a non-empty value."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Error: this field is required.")


def read_int(prompt, minimum, maximum):
    """Ask until the user enters a whole number inside the range."""
    while True:
        text = read_text(prompt)
        try:
            number = int(text)
        except ValueError:
            print("Error: please enter a whole number.")
            continue
        if minimum <= number <= maximum:
            return number
        print(f"Error: the number must be between {minimum} and {maximum}.")


def read_topics():
    """Collect at least MIN_TOPICS topics. An empty line ends the extras."""
    topics = []
    while len(topics) < MIN_TOPICS:
        topics.append(read_text(f"Topic {len(topics) + 1}: "))
    while True:
        extra = input(f"Topic {len(topics) + 1} (Enter to finish): ").strip()
        if not extra:
            return topics
        topics.append(extra)


def add_member(members):
    """Read one member's data and add it to the list."""
    member = {
        "name": read_text("Name: "),
        "age": read_int("Age: ", 1, 120),
        "field": read_text("Learning field: "),
        "confidence": read_int("Python confidence (0-100): ", 0, 100),
        "topics": read_topics(),
    }
    members.append(member)
    print("Member added successfully.")


def get_feedback(confidence):
    """Return the message that matches the rating."""
    if confidence >= 80:
        return "Great progress"
    if confidence >= 50:
        return "Good start, keep practicing"
    return "Keep learning, you will improve"


def format_member(number, member):
    """Build the text block for one member."""
    return (
        f"Member {number}\n"
        f"Name: {member['name']} | Age: {member['age']}\n"
        f"Field: {member['field']} | Python confidence: {member['confidence']}\n"
        f"Topics: {', '.join(member['topics'])}\n"
        f"{get_feedback(member['confidence'])}\n"
    )


def view_members(members):
    """Print all registered members."""
    if not members:
        print("No members registered yet.")
        return
    for number, member in enumerate(members, start=1):
        print(format_member(number, member))


def save_report(members):
    """Write all members to the report file."""
    if not members:
        print("No members to save.")
        return
    try:
        with open(REPORT_FILE, "w", encoding="utf-8") as file:
            file.write("PYTHON LEARNING TRACKER REPORT\n\n")
            for number, member in enumerate(members, start=1):
                file.write(format_member(number, member) + "\n")
    except OSError as error:
        print(f"Error: could not save the report ({error}).")
        return
    print(f"Report saved: {REPORT_FILE}")


def show_menu():
    print("\nPYTHON LEARNING TRACKER")
    print("1. Add member")
    print("2. View members")
    print("3. Save report")
    print("4. Exit")


def main():
    members = []
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()
        if choice == "1":
            add_member(members)
        elif choice == "2":
            view_members(members)
        elif choice == "3":
            save_report(members)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Error: invalid option, choose 1-4.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
