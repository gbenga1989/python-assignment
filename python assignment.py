# Write a Python program that gives a grade depending on the aggregate (total marks over a number of courses).
# 	•	If aggregate > 100 → Outstanding
# 	•	If aggregate ≤ 100 and > 80 → Very Good
# 	•	If aggregate ≤ 80 and > 60 → Credit
# 	•	If aggregate ≤ 60 and > 49 → Pass
# 	•	If aggregate ≤ 50 → Fail


aggregate = float(input("Enter your aggregate score: "))
if aggregate > 100:
    grade = "Outstanding"
elif aggregate > 80:
    grade = "Very Good"
elif aggregate > 60:
    grade = "Credit"
elif aggregate > 49:
    grade = "Pass"
else:
    grade = "Fail"
print(f"Your grade is: {grade}")





# Assignment 2:
# 	1.	Create a Python function that accepts a string and a character, and returns the number of occurrences of that character in the string.
# 	•	Example: def function_name(string, character):
# 	2.	Create another Python function that accepts a list of numbers and returns the second highest number from the list.


def count_character_occurrences(string, character):
    count = string.count(character)
    return count
text = input("Enter a string: ")
char = input("Enter a character to count: ")

print(f"The character '{char}' appears {count_character_occurrences(text, char)} times.")


def second_highest(numbers):
    unique_numbers = list(set(numbers)) 
    unique_numbers.sort(reverse=True)    
    if len(unique_numbers) < 2:
        return "List must contain at least two unique numbers."
    return unique_numbers[1]

# Example usage
nums = [int(x) for x in input("Enter numbers separated by spaces: ").split()]
print(f"The second highest number is: {second_highest(nums)}")



# Assignment 3:
# Create a class called Animal, and three other classes — Dog, Cat, and Lion — that inherit from the Animal class.
# 	•	Attributes: name, breed, and age
# 	•	Method: sound()
# 	•	Each subclass should have its own version of the sound() method to print the sound it makes.


class Animal:
    def __init__(self, name, breed, age):
        self.name = name
        self.breed = breed
        self.age = age

    def sound(self):
        print("This animal makes a sound.")

class Dog(Animal):
    def sound(self):
        print(f"{self.name} says: Woof! Woof!")

class Cat(Animal):
    def sound(self):
        print(f"{self.name} says: Meow!")


class Lion(Animal):
    def sound(self):
        print(f"{self.name} roars: Rooooar!")

if __name__ == "__main__":
    dog = Dog("Buddy", "Golden Retriever", 3)
    cat = Cat("Mittens", "Persian", 2)
    lion = Lion("Simba", "African Lion", 5)
    dog.sound()
    cat.sound()
    lion.sound()





#     Assignment 5:
# Create a Library Management System that contains Library Staff and Users, with the following features:
# 	1.	The system should keep records of books using the following details:
# 	•	Book Title
# 	•	Author (with title and full name)
# 	•	Publisher (with name and establishment year)
# 	•	Production Year
# 	•	Serial Number
# 	•	Genre
# 	2.	The system should be able to search for books by:
# 	•	Book Title
# 	•	Author’s Name
# 	•	Publisher
# 	•	Genre
# 	3.	Staff should be able to add, remove, and delete books from the system.
# 	4.	Staff should be able to register users.
# 	•	The system should always check for a valid Customer ID or Staff ID before executing any command.
# 	5.	Include error handlers in your code to ensure that certain parts of the program execute regardless of errors(for example, using try, except)


class Book:
    def __init__(self, title, author_title, author_name, publisher_name, publisher_year, production_year, serial_number, genre):
        self.title = title
        self.author_title = author_title
        self.author_name = author_name
        self.publisher_name = publisher_name
        self.publisher_year = publisher_year
        self.production_year = production_year
        self.serial_number = serial_number
        self.genre = genre

    def __str__(self):
        return f"{self.title} by {self.author_title} {self.author_name} ({self.production_year})"


class Library:
    def __init__(self):
        self.books = []
        self.users = {}
        self.staff = {}

    def add_book(self, staff_id, book):
        try:
            if staff_id not in self.staff:
                raise PermissionError("Invalid Staff ID. Only staff can add books.")
            self.books.append(book)
            print(f"✅ Book '{book.title}' added successfully.")
        except PermissionError as e:
            print("Error:", e)
        finally:
            print("Add book operation complete.\n")

    def remove_book(self, staff_id, serial_number):
        try:
            if staff_id not in self.staff:
                raise PermissionError("Invalid Staff ID. Only staff can remove books.")
            for book in self.books:
                if book.serial_number == serial_number:
                    self.books.remove(book)
                    print(f"✅ Book '{book.title}' removed successfully.")
                    return
            print("Book not found.")
        except PermissionError as e:
            print("Error:", e)
        finally:
            print("Remove book operation complete.\n")


    def search_by_title(self, title):
        return [book for book in self.books if title.lower() in book.title.lower()]

    def search_by_author(self, author_name):
        return [book for book in self.books if author_name.lower() in book.author_name.lower()]

    def search_by_publisher(self, publisher_name):
        return [book for book in self.books if publisher_name.lower() in book.publisher_name.lower()]

    def search_by_genre(self, genre):
        return [book for book in self.books if genre.lower() in book.genre.lower()]


    def register_user(self, staff_id, user_id, user_name):
        try:
            if staff_id not in self.staff:
                raise PermissionError("Invalid Staff ID. Only staff can register users.")
            self.users[user_id] = user_name
            print(f"✅ User '{user_name}' registered successfully.")
        except PermissionError as e:
            print("Error:", e)
        finally:
            print("User registration operation complete.\n")

    def register_staff(self, staff_id, staff_name):
        self.staff[staff_id] = staff_name
        print(f"✅ Staff '{staff_name}' added successfully.\n")



if __name__ == "__main__":
    library = Library()

   
    library.register_staff("ST001", "Mr. Ade")

  
    book1 = Book("Python for Beginners", "Mr.", "John Doe", "TechPress", 2005, 2021, "SN001", "Programming")
    book2 = Book("Advanced AI", "Dr.", "Jane Smith", "FutureBooks", 2010, 2022, "SN002", "Technology")

    library.add_book("ST001", book1)
    library.add_book("ST001", book2)


    library.register_user("ST001", "US001", "Gbenga Odetoyinbo")

  
    print("🔍 Search by Title:")
    for b in library.search_by_title("Python"):
        print(b)

    print("\n🔍 Search by Author:")
    for b in library.search_by_author("Jane"):
        print(b)

    library.remove_book("ST001", "SN001")

  
    book3 = Book("Deep Sea Engineering", "Engr.", "Michael Cole", "OceanPub", 2015, 2023, "SN003", "Marine")
    library.add_book("ST999", book3)


