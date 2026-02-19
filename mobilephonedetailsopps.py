class Mobile:

    # Constructor to initialize mobile details
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    # Method to apply discount
    def apply_discount(self, discount_amount):
        self.price -= discount_amount
        print("Discount applied:", discount_amount)

    # Method to display mobile details
    def display_mobile(self):
        print("\nBrand:", self.brand)
        print("Model:", self.model)
        print("Price:", self.price)


# Creating object
mobile1 = Mobile("Samsung", "Galaxy S21", 50000)

# Calling methods
mobile1.display_mobile()
mobile1.apply_discount(5000)
mobile1.display_mobile()
