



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
