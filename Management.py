import csv
import os
from prettytable import PrettyTable
from datetime import datetime
a
FILE_NAME = "vehicles.csv"

# Initialize CSV File
def init_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([
                "Vehicle ID", "Date & Time", "Owner Name", "Age", "Gender",
                "Phone", "Vehicle Model", "Vehicle Number",
                "Service Type", "Status"
            ])

# Add New Vehicle Entry
def add_vehicle():
    vid = input("Enter Vehicle ID: ")
    # timestamp
    time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    owner = input("Enter Owner Name: ")
    age = input("Enter Age: ")
    gender = input("Enter Gender (Male/Female/Other): ")
    phone = input("Enter Phone Number: ")
    model = input("Enter Vehicle Model: ")
    number = input("Enter Vehicle Number: ")
    service = input("Enter Service Type (General/Repair/Wash): ")
    status = input("Enter Status (Pending/Completed): ")

    with open(FILE_NAME, 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([
            vid, time_now, owner, age, gender,
            phone, model, number, service, status
        ])
    print("\nVehicle Record Added Successfully!\n")

# View All Vehicle Records
def view_vehicles():
    table = PrettyTable()
    table.field_names = [
        "Vehicle ID", "Date & Time", "Owner Name", "Age", "Gender",
        "Phone", "Vehicle Model", "Vehicle Number",
        "Service Type", "Status"
    ]

    try:
        with open(FILE_NAME, 'r') as file:
            reader = csv.reader(file)
            next(reader)  # Skip header
            for row in reader:
                table.add_row(row)
        print(table)
    except FileNotFoundError:
        print("No records found!")

# Search Vehicle by ID
def search_vehicle():
    vid = input("Enter Vehicle ID to search: ")
    found = False

    try:
        with open(FILE_NAME, 'r') as file:
            reader = csv.reader(file)
            next(reader)
            for row in reader:
                if row[0] == vid:
                    found = True
                    print("\nVehicle Found:\n")
                    table = PrettyTable(["Field", "Details"])
                    fields = [
                        "Vehicle ID", "Date & Time", "Owner Name", "Age", "Gender",
                        "Phone", "Vehicle Model", "Vehicle Number",
                        "Service Type", "Status"
                    ]
                    for i in range(len(fields)):
                        table.add_row([fields[i], row[i]])
                    print(table)
    except FileNotFoundError:
        pass

    if not found:
        print("\nVehicle ID not found!\n")

# Update Vehicle Record
def update_vehicle():
    vid = input("Enter Vehicle ID to update: ")
    updated = False
    data = []

    try:
        with open(FILE_NAME, 'r') as file:
            reader = csv.reader(file)
            header = next(reader)
            data.append(header)

            for row in reader:
                if row[0] == vid:
                    print("\nEnter new details (leave blank to keep previous value)\n")
                    row[2] = input(f"Owner Name ({row[2]}): ") or row[2]
                    row[3] = input(f"Age ({row[3]}): ") or row[3]
                    row[4] = input(f"Gender ({row[4]}): ") or row[4]
                    row[5] = input(f"Phone ({row[5]}): ") or row[5]
                    row[6] = input(f"Vehicle Model ({row[6]}): ") or row[6]
                    row[7] = input(f"Vehicle Number ({row[7]}): ") or row[7]
                    row[8] = input(f"Service Type ({row[8]}): ") or row[8]
                    row[9] = input(f"Status ({row[9]}): ") or row[9]
                    updated = True
                data.append(row)
    except FileNotFoundError:
        print("No records found!")
        return

    if updated:
        with open(FILE_NAME, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerows(data)
        print("\nRecord Updated Successfully!\n")
    else:
        print("\nVehicle ID not found!\n")

# Delete Vehicle Record
def delete_vehicle():
    vid = input("Enter Vehicle ID to delete: ")
    deleted = False
    data = []

    try:
        with open(FILE_NAME, 'r') as file:
            reader = csv.reader(file)
            header = next(reader)
            data.append(header)
            for row in reader:
                if row[0] != vid:
                    data.append(row)
                else:
                    deleted = True
    except FileNotFoundError:
        print("No records found!")
        return

    if deleted:
        with open(FILE_NAME, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerows(data)
        print("\nRecord Deleted Successfully!\n")
    else:
        print("\nVehicle ID not found!\n")

# Menu
def menu():
    init_file()
    while True:
        print("\n========== VEHICLE SERVICE CENTRE MANAGEMENT ==========")
        print("1. Add Vehicle Record")
        print("2. View All Vehicles")
        print("3. Search Vehicle")
        print("4. Update Vehicle Record")
        print("5. Delete Vehicle Record")
        print("6. Exit")
        choice = input("\nEnter your choice: ")

        if choice == '1':
            add_vehicle()
        elif choice == '2':
            view_vehicles()
        elif choice == '3':
            search_vehicle()
        elif choice == '4':
            update_vehicle()
        elif choice == '5':
            delete_vehicle()
        elif choice == '6':
            print("Exiting Program...")
            break
        else:
            print("Invalid choice! Try again.")

if __name__ == '__main__':
    menu()
    