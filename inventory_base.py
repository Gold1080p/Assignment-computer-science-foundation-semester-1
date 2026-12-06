import csv
import os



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



class CsvStorage:
    def __init__(self):
        self.inventory_file = "inventory.csv"
        self.counters_file = "counters.csv"

    # Test:
    #   storage = CsvStorage()
    #   print(storage.inventory_file, storage.counters_file)
    # Result: inventory.csv counters.csv

    def save(self, inventory):
        file = open(self.inventory_file, "w", newline="", encoding="utf-8")
        writer = csv.writer(file)
        writer.writerow(["category", "label", "description"])
        for category in inventory.categories:
            if len(category.devices) == 0:
                writer.writerow([category.name, "", ""])
            for device in category.devices:
                writer.writerow([category.name, device.label, device.description])
        file.close()

        file = open(self.counters_file, "w", newline="", encoding="utf-8")
        writer = csv.writer(file)
        writer.writerow(["letter", "count"])
        for letter in inventory.counters:
            writer.writerow([letter, inventory.counters[letter]])
        file.close()

    # Test:
    #   inventory = Inventory()
    #   inventory.add_category("Laptop")
    #   inventory.add_device("Laptop", "Dell XPS")
    #   inventory.add_category("Mouse")
    #   CsvStorage().save(inventory)
    #   then I opened the two files
    # Result: inventory.csv has these lines:
    #           category,label,description
    #           Laptop,L1,Dell XPS
    #           Mouse,,
    #         counters.csv has these lines:
    #           letter,count
    #           L,1

    def load(self):
        inventory = Inventory()

        if os.path.exists(self.inventory_file):
            file = open(self.inventory_file, newline="", encoding="utf-8-sig")
            reader = csv.DictReader(file)
            for row in reader:
                category = inventory.find_category(row["category"])
                if category is None:
                    category = inventory.add_category(row["category"])
                if row["label"] != "":
                    device = Device(row["label"], category.name, row["description"])
                    category.add_device(device)
            file.close()

        if os.path.exists(self.counters_file):
            file = open(self.counters_file, newline="", encoding="utf-8-sig")
            reader = csv.DictReader(file)
            for row in reader:
                inventory.counters[row["letter"]] = int(row["count"])
            file.close()

        for category in inventory.categories:
            for device in category.devices:
                letter = device.label[0]
                if device.label[1:].isdigit():
                    number = int(device.label[1:])
                    if number > inventory.counters.get(letter, 0):
                        inventory.counters[letter] = number

        return inventory

    # Test (using the files saved in the test above):
    #   inventory = CsvStorage().load()
    #   print([category.name for category in inventory.categories])
    #   print(inventory.find_device("L1").description, inventory.counters)
    # Result: ['Laptop', 'Mouse']
    #         Dell XPS {'L': 1}
    #
    # Extra test (when the csv files do not exist yet):
    #   print(len(CsvStorage().load().categories))
    # Result: 0
    #
    # Extra test (L1 and L2 are saved, then I delete counters.csv and load again):
    #   inventory = CsvStorage().load()
    #   print(inventory.counters)
    #   print(inventory.add_device("Laptop", "Lenovo").label)
    # Result: {'L': 2}
    #         L3
