



class Item:
    def __init__(self, label, description):
        self.label = label              # example: L1
        self.description = description  # example: Dell XPS

    # Test:
    #   item = Item("L1", "Dell XPS")
    #   print(item.label, item.description)
    # Result: L1 Dell XPS



class Device(Item):
    def __init__(self, label, category, description):
        super().__init__(label, description)
        self.category = category

    # Test:
    #   device = Device("L1", "Laptop", "Dell XPS")
    #   print(device.label, device.category, device.description)
    # Result: L1 Laptop Dell XPS



    class Category:
    def __init__(self, name):
        self.name = name
        self.devices = []   # list of Device objects

    # Test:
    #   laptops = Category("Laptop")
    #   print(laptops.name, laptops.devices)
    # Result: Laptop []

    def add_device(self, device):
        self.devices.append(device)

    # Test:
    #   laptops = Category("Laptop")
    #   laptops.add_device(Device("L1", "Laptop", "Dell XPS"))
    #   print(len(laptops.devices))
    # Result: 1

    def find_device(self, label):
        # look at every device and check the label
        for device in self.devices:
            if device.label == label:
                return device
        return None   # nothing found

    # Test:
    #   laptops = Category("Laptop")
    #   laptops.add_device(Device("L1", "Laptop", "Dell XPS"))
    #   print(laptops.find_device("L1").description)
    #   print(laptops.find_device("L9"))
    # Result: Dell XPS
    #         None

    def remove_device(self, label):
        device = self.find_device(label)
        if device is None:
            return False
        self.devices.remove(device)
        return True

    # Test:
    #   laptops = Category("Laptop")
    #   laptops.add_device(Device("L1", "Laptop", "Dell XPS"))
    #   print(laptops.remove_device("L1"))
    #   print(laptops.remove_device("L1"))
    #   print(len(laptops.devices))
    # Result: True
    #         False
    #         0



class Inventory:
    def __init__(self):
        self.categories = []   # list of Category objects
        self.counters = {}

    # Test:
    #   inventory = Inventory()
    #   print(inventory.categories, inventory.counters)
    # Result: [] {}

    def find_category(self, name):
        for category in self.categories:
            if category.name.lower() == name.strip().lower():
                return category
        return None

    # Test:
    #   inventory = Inventory()
    #   inventory.add_category("Laptop")
    #   print(inventory.find_category("LAPTOP").name)
    #   print(inventory.find_category("Mouse"))
    # Result: Laptop
    #         None

    def add_category(self, name):
        name = name.strip()
        if name == "":
            print("Category name cannot be empty.")
            return None
        if self.find_category(name) is not None:
            print("That category already exists.")
            return None
        category = Category(name.capitalize())
        self.categories.append(category)
        return category

    # Test:
    #   inventory = Inventory()
    #   print(inventory.add_category("laptop").name)
    #   print(inventory.add_category("Laptop"))
    #   print(inventory.add_category("   "))
    # Result: Laptop
    #         That category already exists.
    #         None
    #         Category name cannot be empty.
    #         None

    def remove_category(self, name):
        category = self.find_category(name)
        if category is None:
            print("That category does not exist.")
            return False
        self.categories.remove(category)
        return True

    # Test:
    #   inventory = Inventory()
    #   inventory.add_category("Laptop")
    #   print(inventory.remove_category("Laptop"))
    #   print(inventory.remove_category("Laptop"))
    #   print(len(inventory.categories))
    # Result: True
    #         That category does not exist.
    #         False
    #         0

    def find_device(self, label):
        # look for the device in every category
        label = label.strip().upper()
        for category in self.categories:
            device = category.find_device(label)
            if device is not None:
                return device
        return None

# Test:
    #   inventory = Inventory()
    #   inventory.add_category("Laptop")
    #   inventory.add_device("Laptop", "Dell XPS")
    #   print(inventory.find_device("l1").description)
    #   print(inventory.find_device("L9"))
    # Result: Dell XPS
    #         None



def make_label(self, category):
        # first letter of the category + the number
        letter = category.name[0].upper()
        if letter in self.counters:
            self.counters[letter] = self.counters[letter] + 1
        else:
            self.counters[letter] = 1
        return letter + str(self.counters[letter])

    # Test:
    #   inventory = Inventory()
    #   laptops = inventory.add_category("Laptop")
    #   print(inventory.make_label(laptops), inventory.make_label(laptops), inventory.counters)
    # Result: L1 L2 {'L': 2}

    def add_device(self, category_name, description):
        category = self.find_category(category_name)
        if category is None:
            print("That category does not exist.")
            return None
        label = self.make_label(category)
        device = Device(label, category.name, description)
        category.add_device(device)
        return device

    # Test:
    #   inventory = Inventory()
    #   inventory.add_category("Laptop")
    #   print(inventory.add_device("Laptop", "Dell XPS").label)
    #   print(inventory.add_device("Laptop", "HP").label)
    #   print(inventory.add_device("Mouse", "Logitech"))
    # Result: L1
    #         L2
    #         That category does not exist.
    #         None

    def remove_device(self, category_name, label):
        category = self.find_category(category_name)
        if category is None:
            print("That category does not exist.")
            return False
        removed = category.remove_device(label.strip().upper())
        if removed == False:
            print("There is no device with that label in this category.")
        return removed

    # Test:
    #   inventory = Inventory()
    #   inventory.add_category("Laptop")
    #   inventory.add_device("Laptop", "Dell XPS")
    #   print(inventory.remove_device("Laptop", "l1"))
    #   print(inventory.remove_device("Laptop", "L9"))
    #   print(inventory.remove_device("Mouse", "M1"))
    # Result: True
    #         There is no device with that label in this category.
    #         False
    #         That category does not exist.
    #         False
    #
    # Extra test (a removed label is not used again):
    #   add Dell XPS (L1) and HP (L2), remove L2, then add a Lenovo
    #   print(inventory.add_device("Laptop", "Lenovo").label)
    # Result: L3
