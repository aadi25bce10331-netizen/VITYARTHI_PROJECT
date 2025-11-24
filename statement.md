'''Project Statement File for Student Report Card Generator'''

#problem statement

Managing student academic records manually can be error-prone and inefficient. There is a need for a simple, reliable software tool to create, update, view, and delete student report cards digitally with proper storage and retrieval capabilities.

#scope of project

This project focuses on developing a command-line based student report card management system. It enables users to add student details and marks across multiple subjects, compute total and percentage scores, save the data in JSON format for persistence, list all stored report cards, modify existing records, and remove records as necessary. The system is designed to handle basic validations for input data and ensure data integrity.

#target users

School teachers and administrators who maintain student academic records.
Educational institutions looking for a lightweight report card management system.
Students or users learning basic file handling and JSON operations in Python.

#High level features

1- Add new student records with name, roll number, and marks across five subjects.
2- Automatically calculate total marks and percentage.
3- Store records persistently in a JSON file ("students.json").
4- View all stored student report cards in a readable format.
5- Update existing student records based on roll number.
6- Delete student records by roll number.
7- Input validation for empty fields and marks within the valid range (0-100).
8- User-friendly menu-driven interface for easy operation
9- Handles JSON read/write errors gracefully to avoid data loss.