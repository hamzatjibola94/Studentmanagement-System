from menu import Menu
from student_manager import StudentManager
from storage import Storage


def main():
    storage = Storage("data.json")
    manager = StudentManager(storage)
    manager.load()  

    menu = Menu(manager)
    menu.run()      

    manager.save()  


if __name__ == "__main__":
    main()
