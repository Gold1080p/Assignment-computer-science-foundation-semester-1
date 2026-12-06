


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