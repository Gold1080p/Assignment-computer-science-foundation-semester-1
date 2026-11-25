##equiment list##
class equiment:
    def __init__(self, nameid, name, quantity):
        self.nameid = nameid
        self.name = name
        self.quantity = quantity

    def add_device(self, amount):
        if amount > 0:
            self.quantity += amount

    def remove_device(self, amount):
        if 0 < amount <= self.quantity:
             self.quantity -=  amount
        else:
            print(f"not enough {self.name} in stock")

    def __str__(self):
        return f"ID: {self.nameid} | name: {self.name} | qty: {self.quantity}"

        
    
