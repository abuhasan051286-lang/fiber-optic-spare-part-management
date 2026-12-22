
spare_parts = [
    {
        "spare_id": "SP001",
        "module": "SHELFMN5300",
        "manufacture_date": "2013-05-21",
        "part_number": "2424678605",
        "serial_number": "1012013052103470",
        "version": "A7",
        "location": "Jakarta",
        "condition": "Good",
        "status": "Available"
    },
    {
        "spare_id": "SP002",
        "module": "CGF12",
        "manufacture_date": "2013-05-09",
        "part_number": "2424556305",
        "serial_number": "1012013050900660",
        "version": "B4",
        "location": "Jakarta",
        "condition": "Good",
        "status": "Available"
    },
    {
        "spare_id": "SP002",
        "module": "CGF12",
        "manufacture_date": "2013-05-09",
        "part_number": "2424556305",
        "serial_number": "1012013050900400",
        "version": "B4",
        "location": "Jakarta",
        "condition": "Good",
        "status": "Available"
    },
    {
        "spare_id": "SP002",
        "module": "CGF12",
        "manufacture_date": "2013-05-09",
        "part_number": "2424556305",
        "serial_number": "1012013050900730",
        "version": "B4",
        "location": "Jakarta",
        "condition": "Good",
        "status": "Available"
    }
]
def display_all_spare_parts():
    print("=" * 67)
    print("SPARE PART INVENTORY".center(67))
    print("=" * 67)

    print(f"{'Spare ID':<10}{'Module':<16}{'Location':<13}{'Condition':<13}{'Status':<15}")
    print("-" * 67)

    for spare in spare_parts:
        print(f"{spare['spare_id']:<10}"
            f"{spare['module']:<16}"
            f"{spare['location']:<13}"
            f"{spare['condition']:<13}"
            f"{spare['status']:<15}")

    print("-" * 67)
    print("Total Spare Part:", len(spare_parts))


def search_spare_part():
    if len(spare_parts) == 0:
        print("No spare part data available.")
        return

    serial = input("Enter Serial Number: ").strip()

    for spare in spare_parts:
        if spare["serial_number"] == serial:
            print("\nSpare Part Found")
            print("-" * 40)
            print("Spare ID         :", spare["spare_id"])
            print("Module           :", spare["module"])
            print("Manufacture Date :", spare["manufacture_date"])
            print("Part Number      :", spare["part_number"])
            print("Serial Number    :", spare["serial_number"])
            print("Version          :", spare["version"])
            print("Location         :", spare["location"])
            print("Condition        :", spare["condition"])
            print("Status           :", spare["status"])
            return

    print("Serial Number not found.")

def filter_spare_parts(field):
    if len(spare_parts) == 0:
        print("No spare part data available.")
        return

    keyword = input(f"Enter {field.title()}: ").strip().upper()

    print("\n" + "=" * 74)
    print(f"FILTER BY {field.upper()} - {keyword}".center(74))
    print("=" * 74)

    print(f'{"Spare ID":<11}'
          f'{"Module":<16}'
          f'{"Serial Number":<20}'
          f'{"Location":<13}'
          f'{"Status":<14}')

    print("-" * 74)

    count = 0

    for spare in spare_parts:
        if spare[field].upper() == keyword:
            print(f'{spare["spare_id"]:<11}'
                  f'{spare["module"]:<16}'
                  f'{spare["serial_number"]:<20}'
                  f'{spare["location"]:<13}'
                  f'{spare["status"]:<14}')

            count += 1

    print("-" * 74)

    if count == 0:
        print("Data not found.")
    else:
        print("Total Spare Part Found:", count)


def read_menu():
    while True:
        print("\n" + "=" * 52)
        print("READ SPARE PART MENU".center(52))
        print("=" * 52)

        print("1. Display All Spare Parts")
        print("2. Search by Serial Number")
        print("3. Filter by Module")
        print("4. Filter by Location")
        print("5. Filter by Condition")
        print("6. Filter by Status")
        print("7. Back to Main Menu")

        menu = input("Please select menu [1-7]: ")

        if menu == "1":
            display_all_spare_parts()

        elif menu == "2":
            search_spare_part()

        elif menu == "3":
            filter_spare_parts("module")

        elif menu == "4":
            filter_spare_parts("location")

        elif menu == "5":
            filter_spare_parts("condition")

        elif menu == "6":
            filter_spare_parts("status")

        elif menu == "7":
            break

        else:
            print("Invalid menu. Please try again.")

def add_spare_part():
    print("\n" + "=" * 52)
    print("ADD NEW SPARE PART".center(52))
    print("=" * 52)

    serial = input("Enter Serial Number: ").strip()

    for spare in spare_parts:
        if spare["serial_number"] == serial:
            print("Serial Number already exists.")
            return

    print("Serial Number is available.")

    spare_id = input("Enter Spare ID: ").strip().upper()
    module = input("Enter Module Name: ").strip().upper()
    manufacture_date = input("Enter Manufacture Date(YYYY-MM-DD): ").strip()
    part_number = input("Enter Part Number: ").strip()
    version = input("Enter Version: ").strip().upper()
    location = input("Enter Location: ").strip().title()
    condition = input("Enter Condition: ").strip().title()
    status = input("Enter Status: ").strip().title()
    new_spare = {
        "spare_id": spare_id,
        "module": module,
        "manufacture_date": manufacture_date,
        "part_number": part_number,
        "serial_number": serial,
        "version": version,
        "location": location,
        "condition": condition,
        "status": status
    }

    confirm = input("Do you want to save this data? (Y/N): ").strip().upper()

    if confirm == "Y":
        spare_parts.append(new_spare)
        print("Spare Part successfully saved.")

    else:
        print("Data saving cancelled.")


def create_menu():
    while True:
        print("\n" + "=" * 52)
        print("CREATE SPARE PART MENU".center(52))
        print("=" * 52)

        print("1. Add New Spare Part")
        print("2. Back to Main Menu")

        menu = input("Please select menu [1-2]: ")

        if menu == "1":
            add_spare_part()

        elif menu == "2":
            break

        else:
            print("Invalid menu. Please try again.")

def update_location():
    print("\n" + "=" * 52)
    print("UPDATE SPARE PART LOCATION".center(52))
    print("=" * 52)

    serial = input("Enter Serial Number: ").strip()

    for spare in spare_parts:
        if spare["serial_number"] == serial:

            print("Module:", spare["module"])
            print("Current Location:", spare["location"])

            while True:
                new_location = input("Enter New Location: ").strip().title()

                if new_location in ["Jakarta", "Batam", "Surabaya", "Makassar", "Denpasar"]:
                    break
                else:
                    print("Invalid location. Please enter a valid location.")

            confirm = input("Do you want to update this data? (Y/N): ").strip().upper()

            if confirm == "Y":
                spare["location"] = new_location
                print("Location successfully updated.")

            else:
                print("Location update cancelled.")

            return

    print("Serial Number not found.")

def update_menu():
    while True:
        print("\n" + "=" * 52)
        print("UPDATE SPARE PART MENU".center(52))
        print("=" * 52)

        print("1. Update Spare Part Location")
        print("2. Update Spare Part Condition")
        print("3. Update Spare Part Status")
        print("4. Back to Main Menu")

        menu = input("Please select menu [1-4]: ")

        if menu == "1":
            update_location()

        elif menu == "2":
            update_condition()

        elif menu == "3":
            update_status()

        elif menu == "4":
            break


def update_condition():
    print("\n" + "=" * 52)
    print("UPDATE SPARE PART CONDITION".center(52))
    print("=" * 52)

    serial = input("Enter Serial Number: ").strip()

    for spare in spare_parts:
        if spare["serial_number"] == serial:

            print("Module:", spare["module"])
            print("Current Condition:", spare["condition"])

            while True:
                new_condition = input("Enter New Condition (Good/Faulty): ").strip().title()

                if new_condition in ["Good", "Faulty"]:
                    break

                else:
                    print("Invalid condition. Please enter Good or Faulty.")

            confirm = input("Do you want to update this data? (Y/N): ").strip().upper()

            if confirm == "Y":
                spare["condition"] = new_condition
                print("Condition successfully updated.")

            else:
                print("Condition update cancelled.")

            return

    print("Serial Number not found.")



def update_status():
    print("\n" + "=" * 52)
    print("UPDATE SPARE PART STATUS".center(52))
    print("=" * 52)

    serial = input("Enter Serial Number: ").strip()

    for spare in spare_parts:
        if spare["serial_number"] == serial:

            print("Module:", spare["module"])
            print("Current Status:", spare["status"])

            while True:
                new_status = input("Enter New Status (Available/In Use/On Repair): ").strip().title()

                if new_status in ["Available", "In Use", "On Repair"]:
                    break

                else:
                    print("Invalid status. Please enter Available, In Use or On Repair.")

            confirm = input("Do you want to update this data? (Y/N): ").strip().upper()

            if confirm == "Y":
                spare["status"] = new_status
                print("Status successfully updated.")

            else:
                print("Status update cancelled.")

            return

    print("Serial Number not found.")


def delete_spare_part():
    print("\n" + "=" * 52)
    print("DELETE SPARE PART".center(52))
    print("=" * 52)

    serial = input("Enter Serial Number: ").strip()

    for spare in spare_parts:
        if spare["serial_number"] == serial:

            print("Module:", spare["module"])
            print("Location:", spare["location"])
            print("Condition:", spare["condition"])
            print("Status:", spare["status"])

            confirm = input("Do you want to delete this data? (Y/N): ").strip().upper()

            if confirm == "Y":
                spare_parts.remove(spare)
                print("Spare Part successfully deleted.")

            else:
                print("Data deletion cancelled.")

            return

    print("Serial Number not found.")

def delete_menu():
    while True:
        print("\n" + "=" * 52)
        print("DELETE SPARE PART MENU".center(52))
        print("=" * 52)

        print("1. Delete Spare Part by Serial Number")
        print("2. Back to Main Menu")

        menu = input("Please select menu [1-2]: ")

        if menu == "1":
            delete_spare_part()

        elif menu == "2":
            break

        else:
            print("Invalid menu. Please try again.")
            

def main_menu():
    while True:
        print("\n" + "=" * 52)
        print("FIBER OPTIC SPARE PART MANAGEMENT SYSTEM".center(52))
        print("=" * 52)

        print("1. Read Spare Part Data")
        print("2. Create Spare Part Data")
        print("3. Update Spare Part Data")
        print("4. Delete Spare Part Data")
        print("5. Exit Program")

        menu = input("Please select menu [1-5]: ")

        if menu == "1":
            read_menu()

        elif menu == "2":
            create_menu()

        elif menu == "3":
            update_menu()

        elif menu == "4":
            delete_menu()

        elif menu == "5":
            print("Thank you for using this program.")
            break

        else:
            print("Invalid menu. Please try again.")


main_menu()
