from inventory_base import CsvStorage
from loan_base import Borrower, LoanCsvStorage

DEFAULT_DAYS = 7 


class LabApp:
    def __init__(self):
        self.inventory_storage = CsvStorage()
        self.loan_storage = LoanCsvStorage()
        self.inventory = self.inventory_storage.load()
        self.loans = self.loan_storage.load()

    def save_all(self):
        self.inventory_storage.save(self.inventory)
        self.loan_storage.save(self.loans)

    def view_inventory(self):
        if len(self.inventory.categories) == 0:
            print("The inventory is empty.")
            return
        print("")
        print("===== INVENTORY =====")
        for category in self.inventory.categories:
            print("")
            print(category.name + " (" + str(len(category.devices)) + ")")
            if len(category.devices) == 0:
                print("   (no devices)")
            for device in category.devices:
                loan = self.loans.get_active_loan(device.label)
                if loan is None:
                    status = "available"
                else:
                    status = "ON LOAN to " + str(loan.borrower) + ", due " + str(loan.due_date)
                description = device.description
                if description == "":
                    description = "(no description)"
                print("   " + device.label + " - " + description + " - " + status)

    def ask_category(self):
        if len(self.inventory.categories) > 0:
            names = []
            for category in self.inventory.categories:
                names.append(category.name)
            print("Categories: " + ", ".join(names))
        return input("Category name: ")

    def add_category(self):
        name = input("New category name (example: Laptop): ")
        category = self.inventory.add_category(name)
        if category is not None:
            print("Category " + category.name + " added.")

    def remove_category(self):
        name = self.ask_category()
        category = self.inventory.find_category(name)
        if category is None:
            print("That category does not exist.")
            return

        for device in category.devices:
            if self.loans.is_loaned(device.label):
                print("Cannot remove it, " + device.label + " is still on loan.")
                return

        if len(category.devices) > 0:
            sure = input("This category has " + str(len(category.devices)) + " device(s). Remove all of them? (y/n): ")
            if sure.strip().lower() != "y":
                print("Cancelled.")
                return

        self.inventory.remove_category(name)
        print("Category removed.")

    def add_device(self):
        name = self.ask_category()
        description = input("Description (brand/model, can be empty): ").strip()
        device = self.inventory.add_device(name, description)
        if device is not None:
            print("Device added. Its label is " + device.label + ".")

    def remove_device(self):
        name = self.ask_category()
        label = input("Label of the device to remove (example: L1): ").strip().upper()
        # cannot remove a device that is on loan
        if self.loans.is_loaned(label):
            print(label + " is on loan so it cannot be removed.")
            return
        if self.inventory.remove_device(name, label):
            print("Device removed.")


    def loan_device(self):
        label = input("Label of the device to loan (example: L1): ").strip().upper()
        if self.inventory.find_device(label) is None:
            print("There is no device with the label " + label + ".")
            return
        if self.loans.is_loaned(label):
            current = self.loans.get_active_loan(label)
            print(label + " is already loaned to " + str(current.borrower) + ".")
            return

        name = input("Borrower name: ").strip()
        student_id = input("Student ID: ").strip()
        if name == "" or student_id == "":
            print("The name and the student ID cannot be empty.")
            return

        days_text = input("How many days? (press Enter for " + str(DEFAULT_DAYS) + "): ").strip()
        if days_text == "":
            days = DEFAULT_DAYS
        elif days_text.isdigit():
            days = int(days_text)
        else:
            print("Please type a number of days.")
            return

        borrower = Borrower(name, student_id)
        loan = self.loans.loan_item(label, borrower, days)
        if loan is not None:
            print(label + " loaned to " + str(loan.borrower) + ". Due back on " + str(loan.due_date) + ".")

    def return_device(self):
        label = input("Label of the device being returned (example: L1): ").strip().upper()
        loan = self.loans.return_item(label)
        if loan is not None:
            print(label + " returned by " + str(loan.borrower) + ".")
            if loan.days_overdue() > 0:
                print("It was " + str(loan.days_overdue()) + " day(s) late.")

    def view_current_loans(self):
        loans = self.loans.active_loans()
        if len(loans) == 0:
            print("Nothing is on loan right now.")
            return
        print("")
        print("===== CURRENT LOANS =====")
        for loan in loans:
            line = loan.label + " - " + str(loan.borrower) + " - out " + str(loan.date_out) + " - due " + str(loan.due_date)
            if loan.is_overdue():
                line = line + "  ** OVERDUE by " + str(loan.days_overdue()) + " day(s) **"
            print("   " + line)

    def view_overdue_loans(self):
        loans = self.loans.overdue_loans()
        if len(loans) == 0:
            print("There are no overdue loans.")
            return
        print("")
        print("===== OVERDUE LOANS =====")
        for loan in loans:
            print("   " + loan.label + " - " + str(loan.borrower) + " - due " + str(loan.due_date)
                  + " - " + str(loan.days_overdue()) + " day(s) late")

    def view_history(self):
        loans = self.loans.history()
        if len(loans) == 0:
            print("No loans have been made yet.")
            return
        print("")
        print("===== LOAN HISTORY (newest first) =====")
        for loan in loans:
            if loan.date_returned is None:
                back = "NOT RETURNED"
            else:
                back = "returned " + str(loan.date_returned)
            print("   " + loan.label + " - " + str(loan.borrower) + " - out " + str(loan.date_out)
                  + " - due " + str(loan.due_date) + " - " + back)


    def run(self):
        while True:
            print("")
            print("--- Computer Lab Inventory and Loans ---")
            print("1. View inventory")
            print("2. Add category")
            print("3. Remove category")
            print("4. Add device")
            print("5. Remove device")
            print("6. Loan a device")
            print("7. Return a device")
            print("8. View current loans")
            print("9. View overdue loans")
            print("10. View loan history")
            print("0. Exit")
            choice = input("Choose an option: ").strip()

            if choice == "1":
                self.view_inventory()
            elif choice == "2":
                self.add_category()
            elif choice == "3":
                self.remove_category()
            elif choice == "4":
                self.add_device()
            elif choice == "5":
                self.remove_device()
            elif choice == "6":
                self.loan_device()
            elif choice == "7":
                self.return_device()
            elif choice == "8":
                self.view_current_loans()
            elif choice == "9":
                self.view_overdue_loans()
            elif choice == "10":
                self.view_history()
            elif choice == "0":
                print("Goodbye!")
                break
            else:
                print("Invalid option, try again.")

            self.save_all() 


app = LabApp()
app.run()

