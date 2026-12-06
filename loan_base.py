import csv
import os
from datetime import date, timedelta


class Person:
    def __init__(self, name):
        self.name = name

    # Test:
    #   person = Person("Alice")
    #   print(person.name)
    # Result: Alice

    def __str__(self):
        return self.name

    # Test:
    #   print(Person("Alice"))
    # Result: Alice



class Borrower(Person):
    def __init__(self, name, student_id):
        super().__init__(name)
        self.student_id = student_id

    # Test:
    #   borrower = Borrower("Alice", "S001")
    #   print(borrower.name, borrower.student_id)
    # Result: Alice S001

    def __str__(self):
        return self.name + " (" + self.student_id + ")"

    # Test:
    #   print(Borrower("Alice", "S001"))
    # Result: Alice (S001)



class Loan:
    def __init__(self, label, borrower, date_out, due_date, date_returned=None):
        self.label = label
        self.borrower = borrower
        self.date_out = date_out
        self.due_date = due_date
        self.date_returned = date_returned 

    # Test:
    #   loan = Loan("L1", Borrower("Alice", "S001"), date(2026, 12, 1), date(2026, 12, 8))
    #   print(loan.label, loan.borrower, loan.date_out, loan.due_date, loan.date_returned)
    # Result: L1 Alice (S001) 2026-12-01 2026-12-08 None

    def is_active(self):
        if self.date_returned is None:
            return True
        return False

    # Test:
    #   loan = Loan("L1", Borrower("Alice", "S001"), date(2026, 12, 1), date(2026, 12, 8))
    #   print(loan.is_active())
    #   loan.date_returned = date(2026, 12, 5)
    #   print(loan.is_active())
    # Result: True
    #         False



    def days_overdue(self):
        if self.date_returned is None:
            end_date = date.today()
        else:
            end_date = self.date_returned
        days = (end_date - self.due_date).days
        if days < 0:
            days = 0
        return days

    # Test (returned 3 days after the due date):
    #   loan = Loan("L1", Borrower("Alice", "S001"), date(2026, 11, 20), date(2026, 12, 1), date(2026, 12, 4))
    #   print(loan.days_overdue())
    # Result: 3
    #
    # Test (returned before the due date):
    #   loan = Loan("L1", Borrower("Alice", "S001"), date(2026, 11, 20), date(2026, 12, 20), date(2026, 12, 4))
    #   print(loan.days_overdue())
    # Result: 0



    def is_overdue(self):
        if self.is_active() and self.days_overdue() > 0:
            return True
        return False

    # Test (not returned and the due date was 2 days ago):
    #   today = date.today()
    #   loan = Loan("L1", borrower, today - timedelta(days=9), today - timedelta(days=2))
    #   print(loan.is_overdue(), loan.days_overdue())
    # Result: True 2
    #
    # Test (not returned but still has 7 days left):
    #   loan = Loan("L1", borrower, today, today + timedelta(days=7))
    #   print(loan.is_overdue())
    # Result: False
    #
    # Test (it was late but already returned):
    #   loan = Loan("L1", borrower, today - timedelta(days=9), today - timedelta(days=2), today)
    #   print(loan.is_overdue())
    # Result: False



    class LoanManager:
    def __init__(self):
        self.loans = [] 

    # Test:
    #   manager = LoanManager()
    #   print(manager.loans)
    # Result: []

    def get_active_loan(self, label):
        for loan in self.loans:
            if loan.label == label and loan.is_active():
                return loan
        return None

    # Test:
    #   manager = LoanManager()
    #   manager.loan_item("L1", Borrower("Alice", "S001"), 7)
    #   print(manager.get_active_loan("L1").borrower)
    #   print(manager.get_active_loan("L2"))
    # Result: Alice (S001)
    #         None

    def is_loaned(self, label):
        if self.get_active_loan(label) is None:
            return False
        return True

    # Test:
    #   manager = LoanManager()
    #   print(manager.is_loaned("L1"))
    #   manager.loan_item("L1", Borrower("Alice", "S001"), 7)
    #   print(manager.is_loaned("L1"))
    # Result: False
    #         True

    def loan_item(self, label, borrower, days):
        if self.is_loaned(label):
            current = self.get_active_loan(label)
            print(label + " is already loaned to " + str(current.borrower) + ".")
            return None
        if days < 1:
            print("The loan period must be at least 1 day.")
            return None
        today = date.today()
        loan = Loan(label, borrower, today, today + timedelta(days=days))
        self.loans.append(loan)
        return loan

    # Test:
    #   manager = LoanManager()
    #   alice = Borrower("Alice", "S001")
    #   loan = manager.loan_item("L1", alice, 7)
    #   print((loan.due_date - loan.date_out).days)
    #   print(manager.loan_item("L1", Borrower("Bob", "S002"), 7))
    #   print(manager.loan_item("L2", alice, 0))
    # Result: 7
    #         L1 is already loaned to Alice (S001).
    #         None
    #         The loan period must be at least 1 day.
    #         None

    def return_item(self, label):
        loan = self.get_active_loan(label)
        if loan is None:
            print(label + " is not on loan.")
            return None
        loan.date_returned = date.today()
        return loan

    # Test:
    #   manager = LoanManager()
    #   manager.loan_item("L1", Borrower("Alice", "S001"), 7)
    #   loan = manager.return_item("L1")
    #   print(loan.date_returned == date.today())
    #   print(manager.return_item("L1"))
    # Result: True
    #         L1 is not on loan.
    #         None

    def active_loans(self):
        result = []
        for loan in self.loans:
            if loan.is_active():
                result.append(loan)
        return result

    # Test (loan L1 and L2, then return L1):
    #   print([loan.label for loan in manager.active_loans()])
    # Result: ['L2']

    def overdue_loans(self):
        result = []
        for loan in self.loans:
            if loan.is_overdue():
                result.append(loan)
        return result

    # Test (L1 was due 2 days ago and not returned, L2 was loaned today for 7 days):
    #   print([loan.label for loan in manager.overdue_loans()])
    # Result: ['L1']



def history(self):
        result = self.loans.copy()
        result.reverse()
        return result

    # Test (loan L1 first and then L2):
    #   print([loan.label for loan in manager.history()])
    #   print([loan.label for loan in manager.loans])
    # Result: ['L2', 'L1']
    #         ['L1', 'L2']



    class LoanCsvStorage:
    def __init__(self):
        self.filename = "loans.csv"

    # Test:
    #   print(LoanCsvStorage().filename)
    # Result: loans.csv

    def save(self, manager):
        file = open(self.filename, "w", newline="", encoding="utf-8")
        writer = csv.writer(file)
        writer.writerow(["label", "name", "student_id", "date_out", "due_date", "date_returned"])
        for loan in manager.loans:
            returned = ""
            if loan.date_returned is not None:
                returned = loan.date_returned.isoformat()
            writer.writerow([loan.label, loan.borrower.name, loan.borrower.student_id,
                             loan.date_out.isoformat(), loan.due_date.isoformat(), returned])
        file.close()

    # Test (if today is 2026-12-05):
    #   manager = LoanManager()
    #   alice = Borrower("Alice", "S001")
    #   manager.loan_item("L1", alice, 7)
    #   manager.loan_item("L2", alice, 3)
    #   manager.return_item("L2")
    #   LoanCsvStorage().save(manager)
    #   then I opened loans.csv
    # Result: label,name,student_id,date_out,due_date,date_returned
    #         L1,Alice,S001,2026-12-05,2026-12-12,
    #         L2,Alice,S001,2026-12-05,2026-12-08,2026-12-05

    def load(self):
        manager = LoanManager()
        if os.path.exists(self.filename):
            file = open(self.filename, newline="", encoding="utf-8-sig")
            reader = csv.DictReader(file)
            for row in reader:
                borrower = Borrower(row["name"], row["student_id"])
                date_out = date.fromisoformat(row["date_out"])
                due_date = date.fromisoformat(row["due_date"])
                date_returned = None
                if row["date_returned"] != "":
                    date_returned = date.fromisoformat(row["date_returned"])
                loan = Loan(row["label"], borrower, date_out, due_date, date_returned)
                manager.loans.append(loan)
            file.close()
        return manager

    # Test (using the loans.csv saved in the test above):
    #   manager = LoanCsvStorage().load()
    #   print(len(manager.loans), manager.loans[0].borrower, manager.loans[1].date_returned)
    # Result: 2 Alice (S001) 2026-12-05
    #
    # Extra test (when loans.csv does not exist yet):
    #   print(len(LoanCsvStorage().load().loans))
    # Result: 0

