Student Management System (OOP) 

How to run 

1) Open Command Prompt

2) Run:
   python main.py

Requirements
------------
- Python 3.1.2 

Files
-----
- main.py            : runs the program
- menu.py            : user interaction (dynamic menu)
- student_manager.py : core system logic
- storage.py         : JSON persistence
- models/
  - person.py        : abstract base class
  - student.py       : student model (inherits Person)
  - course.py        : course model
  - enrollment.py    : enrollment model
