
class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def get_total(self):
        return self.price * self.quantity

class Bill:
    def __init__(self, tax_rate=18):
        self.products = []
        self.tax_rate = tax_rate

    def add_product(self, product):
        self.products.append(product)

    def calculate_total(self):
        subtotal = sum(
            product.get_total() for product in self.products
        )

        tax = subtotal * self.tax_rate / 100
        grand_total = subtotal + tax

        return subtotal, tax, grand_total

    def display_bill(self):
        print("\n" + "=" * 65)
        print("                  CUSTOMER BILL")
        print("=" * 65)

        print(f"{'Product':<20}{'Price':>12}{'Qty':>8}{'Total':>15}")
        print("-" * 65)

        for product in self.products:
            print(
                f"{product.name:<20}"
                f"{product.price:>12.2f}"
                f"{product.quantity:>8}"
                f"{product.get_total():>15.2f}"
            )

        print("-" * 65)

        subtotal, tax, grand_total = self.calculate_total()

        print(f"{'Subtotal:':>45} Rs. {subtotal:.2f}")
        print(f"{'GST (' + str(self.tax_rate) + '%):':>45} Rs. {tax:.2f}")
        print("=" * 65)
        print(f"{'Grand Total:':>45} Rs. {grand_total:.2f}")
        print("=" * 65)
        print("             THANK YOU FOR SHOPPING!")

# Main Program
bill = Bill(18)

print("----- BILLING SYSTEM -----")

while True:
    name = input("\nEnter product name (or 'done' to finish): ")

    if name.lower() == "done":
        break

    try:
        price = float(input("Enter product price: "))
        quantity = int(input("Enter product quantity: "))

        if price <= 0 or quantity <= 0:
            print("Price and quantity must be positive!")
            continue

        product = Product(name, price, quantity)
        bill.add_product(product)

        print("Product added successfully!")

    except ValueError:
        print("Invalid input! Enter valid price and quantity.")

if bill.products:
    bill.display_bill()
else:
    print("No products added. Bill cannot be generated.")