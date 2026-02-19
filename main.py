class Device:
    def __init__(self, name, price, stock, warranty_period):
        self.name = name
        self.price = price
        self.stock = stock
        self.warranty_period = warranty_period

    def __str__(self):
        return f"Name: {self.name} | Price: ${self.price} | Stock: {self.stock} | Warranty: {self.warranty_period} months"

    def apply_discount(self, discount_percentage):
        self.price -= self.price * (discount_percentage / 100)

    def is_available(self, amount):
        return self.stock >= amount

    def reduce_stock(self, amount):
        if self.is_available(amount):
            self.stock -= amount 


class Smartphone(Device):
    def __init__(self, name, price, stock, warranty_period, screen_size, battery_life):
        super().__init__(name, price, stock, warranty_period)
        self.screen_size = screen_size
        self.battery_life = battery_life

    def __str__(self):
        return (super().__str__() +
                f" | Screen Size: {self.screen_size}\" | Battery Life: {self.battery_life} hrs")

    def make_call(self):
        print(f"{self.name} is making a call...")

    def install_app(self):
        print(f"Installing app on {self.name}...")


class Laptop(Device):
    def __init__(self, name, price, stock, warranty_period, ram_size, processor_speed):
        super().__init__(name, price, stock, warranty_period)
        self.ram_size = ram_size
        self.processor_speed = processor_speed

    def __str__(self):
        return (super().__str__() +
                f" | RAM: {self.ram_size}GB | Processor: {self.processor_speed}GHz")

    def run_program(self):
        print(f"{self.name} is running a program...")

    def use_keyboard(self):
        print(f"Typing on {self.name} keyboard...")


class Tablet(Device):
    def __init__(self, name, price, stock, warranty_period, screen_resolution, weight):
        super().__init__(name, price, stock, warranty_period)
        self.screen_resolution = screen_resolution
        self.weight = weight

    def __str__(self):
        return (super().__str__() +
                f" | Resolution: {self.screen_resolution} | Weight: {self.weight}g")

    def browse_internet(self):
        print(f"Browsing internet on {self.name}...")

    def use_touchscreen(self):
        print(f"Using touchscreen on {self.name}...")


class Cart:
    def __init__(self):
        self.items = []
        self.total_price = 0

    def add_device(self, device, amount):
        if device.is_available(amount):
            self.items.append((device, amount))
            self.total_price += device.price * amount
            print(f"{amount} x {device.name} added to cart.")
        else:
            print("Not enough stock available!")

    def remove_device(self, device, amount):
        for item in self.items:
            if item[0] == device:
                self.items.remove(item)
                self.total_price -= device.price * amount
                print(f"{amount} x {device.name} removed from cart.")
                return
        print("Device not found in cart.")

    def get_total_price(self):
        return self.total_price

    def print_items(self):
        if not self.items:
            print("Cart is empty.")
            return

        print("\nItems in Cart:")
        for device, amount in self.items:
            print(f"{device.name} | Quantity: {amount} | Subtotal: ${device.price * amount}")
        print(f"Total Price: ${self.total_price}")

    def checkout(self):
        if not self.items:
            print("Cart is empty.")
            return

        for device, amount in self.items:
            if not device.is_available(amount):
                print(f"{device.name} is out of stock!")
                return

        for device, amount in self.items:
            device.reduce_stock(amount)

        print("\nCheckout Successful!")
        self.print_items()
        self.items.clear()
        self.total_price = 0



devices = [
    Smartphone("iPhone 14", 999, 10, 24, 6.1, 20),
    Smartphone("Samsung S23", 899, 15, 24, 6.5, 22),
    Smartphone("Google Pixel 8", 799, 12, 24, 6.2, 21),
    Smartphone("OnePlus 11", 749, 8, 24, 6.7, 24),
    Smartphone("Xiaomi 13", 699, 14, 24, 6.4, 23),

    Laptop("MacBook Pro", 1999, 5, 36, 16, 3.2),
    Laptop("Dell XPS 13", 1499, 7, 24, 16, 3.0),
    Laptop("HP Spectre", 1399, 6, 24, 16, 2.8),
    Laptop("Lenovo ThinkPad", 1299, 10, 24, 8, 2.6),
    Laptop("Asus ROG", 1799, 4, 24, 32, 3.5),

    Tablet("iPad Pro", 1099, 9, 24, "2048x1536", 470),
    Tablet("Samsung Tab S8", 899, 11, 24, "2560x1600", 500),
    Tablet("Microsoft Surface Go", 599, 13, 24, "1920x1280", 544),
    Tablet("Lenovo Tab P12", 499, 10, 24, "2000x1200", 480),
    Tablet("Amazon Fire HD", 299, 20, 12, "1280x800", 465),

    Smartphone("Sony Xperia 5", 799, 6, 24, 6.1, 18),
    Laptop("Acer Swift 3", 999, 9, 24, 8, 2.4),
    Tablet("Huawei MatePad", 549, 8, 24, "2000x1200", 450),
    Smartphone("Motorola Edge", 699, 7, 24, 6.6, 20),
    Laptop("MSI Creator", 1899, 3, 24, 32, 3.4),
]


cart = Cart()

while True:
    print("\n==== Electronic Store ====")
    print("1. Show Devices")
    print("2. Show Cart")
    print("3. Checkout")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        print("\nAvailable Devices:")
        for index, device in enumerate(devices):
            print(f"{index + 1}. {device}")

        device_choice = input("Select device number to add to cart (0 to cancel): ")

        if device_choice != '0':
            try:
                device_choice = int(device_choice)
                if 1 <= device_choice <= len(devices):
                    while True:
                        try:
                            quantity = int(input("Enter quantity: "))
                            if quantity > 0:
                                cart.add_device(devices[device_choice - 1], quantity)
                                break
                            else:
                                print("Quantity must be greater than 0.")
                        except ValueError:
                            print("Invalid quantity. Enter a number.")
                else:
                    print("Invalid device number.")
            except ValueError:
                print("Invalid input.")

    elif choice == "2":
        cart.print_items()

    elif choice == "3":
        cart.checkout()

    elif choice == "4":
        print("Thank you for shopping!")
        break

    else:
        print("Invalid option.")
