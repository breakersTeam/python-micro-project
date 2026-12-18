from datetime import datetime


def get_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field is required. Please try again.")


def get_number(prompt, min_value, max_value):
    while True:
        raw = input(prompt).strip()
        try:
            num = int(raw)
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        if min_value <= num <= max_value:
            return num
        print(f"Please enter a number between {min_value} and {max_value}.")


def get_feedback(score):
    if score >= 80:
        return "Great progress"
    elif score >= 50:
        return "Good start, keep practicing"
    return "Keep learning, you will improve"


def add_member(members):
    print("\n--- Add New Member ---")
    name = get_text("Name: ")
    age = get_number("Age: ", 10, 100)
    field = get_text("Learning field: ")
    confidence = get_number("Python confidence (0-100): ", 0, 100)

    print("Enter at least 3 topics learned:")
    topics = []
    for i in range(1, 4):
        topic = get_text(f"Topic {i}: ")
        topics.append(topic)

    while True:
        more = input("Add another topic? (y/n): ").strip().lower()
        if more == "y":
            topics.append(get_text(f"Topic {len(topics) + 1}: "))
        elif more in ("n", ""):
            break
        else:
            print("Please type 'y' or 'n'.")

    member = {
        "name": name,
        "age": age,
        "field": field,
        "confidence": confidence,
        "topics": topics,
    }
    members.append(member)
    print(f"\nAdded {name} successfully.")


def build_summary(members):
    total = len(members)
    avg_score = sum(m["confidence"] for m in members) / total

    topic_counts = {}
    for m in members:
        for topic in m["topics"]:
            key = topic.lower()
            topic_counts[key] = topic_counts.get(key, 0) + 1

    top_topic = max(topic_counts, key=topic_counts.get)
    return total, avg_score, top_topic.title(), topic_counts[top_topic]


def view_members(members):
    if not members:
        print("\nNo members added yet.")
        return

    print("\n--- Registered Members ---")
    for i, m in enumerate(members, start=1):
        print(f"\nMember {i}")
        print(f"Name: {m['name']} | Age: {m['age']}")
        print(f"Field: {m['field']} | Python confidence: {m['confidence']}")
        print(f"Topics: {', '.join(m['topics'])}")
        print(get_feedback(m["confidence"]))

    total, avg_score, top_topic, count = build_summary(members)
    print("\n--- Team Summary ---")
    print(f"Total members: {total}")
    print(f"Average confidence: {avg_score:.1f}/100")
    print(f"Most common topic: {top_topic} ({count} member(s))")


def save_report(members, filename="learning_report.txt"):
    if not members:
        print("\nNothing to save. Add at least one member first.")
        return

    total, avg_score, top_topic, count = build_summary(members)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

    lines = [
        "BREAKERS AI - PYTHON LEARNING TRACKER",
        f"Generated on: {timestamp}",
        "=" * 40,
        "",
    ]

    for i, m in enumerate(members, start=1):
        lines.append(f"Member {i}")
        lines.append(f"Name: {m['name']} | Age: {m['age']}")
        lines.append(f"Field: {m['field']} | Python confidence: {m['confidence']}")
        lines.append(f"Topics: {', '.join(m['topics'])}")
        lines.append(f"Feedback: {get_feedback(m['confidence'])}")
        lines.append("-" * 40)

    lines.extend([
        "",
        "TEAM SUMMARY",
        f"Total members: {total}",
        f"Average confidence: {avg_score:.1f}/100",
        f"Most common topic: {top_topic} ({count} member(s))",
    ])

    try:
        with open(filename, "w", encoding="utf-8") as file:
            file.write("\n".join(lines) + "\n")
        print(f"\nReport saved to {filename}")
    except OSError as error:
        print(f"\nCould not save file: {error}")


def main():
    members = []

    while True:
        print("\nPYTHON LEARNING TRACKER")
        print("1. Add member")
        print("2. View members")
        print("3. Save report")
        print("4. Exit")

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
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()