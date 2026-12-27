import sqlite3

import os

ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD")


def search_student():
    name = input("Enter student name: ")

    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()

    query = "SELECT * FROM students WHERE name = ?"
    cursor.execute(query, (name,))

    cursor.execute(query)

    results = cursor.fetchall()

    for student in results:
        print(student)

    connection.close()


def admin_login():
    if not ADMIN_PASSWORD:
        print("Admin password is not configured!")
        return
    password = input("Enter admin password: ")

    if password == ADMIN_PASSWORD:
        print("Login successful!")
    else:
        print("Access denied!")


def main():
    print("1. Search Student")
    print("2. Admin Login")

    choice = input("Choose an option: ")

    if choice == "1":
        search_student()
    elif choice == "2":
        admin_login()
    else:
        print("Invalid choice!")


main()