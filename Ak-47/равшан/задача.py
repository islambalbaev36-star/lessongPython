# Класс Book
class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
        self.is_available = True
    def info(self):
        return f"Название: {self.title}, Автор: {self.author}, Год: {self.year}"
    def borrow(self):
        if self.is_available:
            self.is_available = False
            return f"Книга '{self.title}' успешно взята."
        else:
            return f"Книга '{self.title}' недоступна."
    def return_book(self):
        self.is_available = True
        return f"Книга '{self.title}' возвращена."
# Класс Student
class Student:
    def __init__(self, name, group):
        self.courses = []
        self.name = name
        self.group = group
        
    def enroll(self, course):
        course.add_student(self)
        self.courses.append(course)
        return f"{self.name} записан на курс '{course.name}'."
# Класс Course
class Course:
    def __init__(self, name):
        self.name = name
        self.students = []

    def add_student(self, student):
        self.students.append(student)
        return f"Студент {student.name} добавлен в курс '{self.name}'."
    
book1 = Book("Война и мир", "Лев   Толстой", 1869)
print(book1.info())
print(book1.borrow())
print(book1.return_book())

student1 = Student("Алексей", "Группа A")
course1 = Course("История России")
print(student1.enroll(course1))

