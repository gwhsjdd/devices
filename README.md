Electronic Device Shopping Cart System

Description
This project implements an electronic device store using Object-Oriented Programming and Inheritance in Python.
The system allows customers to:
View available devices
Add devices to cart
Remove devices
Checkout
Manage stock automatically

Classes Implemented
1. Device (Base Class)

Attributes:
name
price
stock
warranty_period

Methods:
display_info()
apply_discount()
is_available()
reduce_stock()

2. Smartphone (Derived from Device)
Additional Attributes:
screen_size
battery_life

3. Laptop (Derived from Device)
Additional Attributes:
ram_size
processor_speed

4. Tablet (Derived from Device)
Additional Attributes:
screen_resolution
weight

5. Cart Class

add_device()
remove_device()
get_total_price()
print_items()
checkout()

▶ How to Run

Install Python 3
Save the file as main.py
Run:python main.py