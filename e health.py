# -*- coding: utf-8 -*-
"""
Created on Tue Mar 24 15:43:13 2026

@author: AIEMS
"""

import json
import os

FILE_NAME = "patients.json"

# Load data
def load_data():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        return json.load(file)

# Save data
def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

# Add patient
def add_patient():
    data = load_data()
    patient = {
        "id": input("Enter Patient ID: "),
        "name": input("Enter Name: "),
        "age": input("Enter Age: "),
        "gender": input("Enter Gender: "),
        "disease": input("Enter Disease: "),
        "doctor": input("Assigned Doctor: ")
    }
    data.append(patient)
    save_data(data)
    print("Patient added successfully!\n")

# View all patients
def view_patients():
    data = load_data()
    if not data:
        print("No records found.\n")
        return
    for p in data:
        print(p)
    print()

# Search patient
def search_patient():
    pid = input("Enter Patient ID: ")
    data = load_data()
    for p in data:
        if p["id"] == pid:
            print(p)
            return
    print("Patient not found.\n")

# Update patient
def update_patient():
    pid = input("Enter Patient ID to update: ")
    data = load_data()
    for p in data:
        if p["id"] == pid:
            p["name"] = input("Enter new name: ")
            p["age"] = input("Enter new age: ")
            p["disease"] = input("Enter new disease: ")
            save_data(data)
            print("Updated successfully!\n")
            return
    print("Patient not found.\n")

# Delete patient
def delete_patient():
    pid = input("Enter Patient ID to delete: ")
    data = load_data()
    new_data = [p for p in data if p["id"] != pid]
    save_data(new_data)
    print("Deleted successfully!\n")

# Menu
def menu():
    while True:
        print("==== E-Health System ====")
        print("1. Add Patient")
        print("2. View Patients")
        print("3. Search Patient")
        print("4. Update Patient")
        print("5. Delete Patient")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_patient()
        elif choice == "2":
            view_patients()
        elif choice == "3":
            search_patient()
        elif choice == "4":
            update_patient()
        elif choice == "5":
            delete_patient()
        elif choice == "6":
            print("Exiting...")
            break
        else:
            print("Invalid choice!\n")

# Run program
menu()