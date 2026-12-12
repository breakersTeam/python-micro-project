class Breakers:
    def __init__(self, members):
        self.members = members

    def insert_member(self, member):
        self.members.append(member)

    def list_members(self):
        print(self.members)

    def save_members(self):
        file = open("members.txt", "w")
        for member in self.members:
            file.write(str(member) + "\n")


class Member:
    def __init__(self, name, age, division, rating, topics):
        self.name = name
        self.age = age
        self.division = division
        self.rating = rating
        self.topics = topics


def main():
    breakers = Breakers(members=[])
    print("Welcome to the Breakers!")
    print("1. add a member")
    print("2. view all members")
    print("3. save members in a file")
    print("4. quit a member")
    option = int(input("enter a number: "))

    while True:
        if option == 1:
            breakers.insert_member(
                member=Member(
                    name=input("enter member's name: "),
                    age=int(input("enter member's age: ")),
                    division=input("enter member's division: "),
                    rating=int(input("enter member's rating: ")),
                    topics=input("enter member's topics: "),
                )
            )


if __name__ == '__main__':
    main()
