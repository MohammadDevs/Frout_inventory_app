import csv
 
def get_fruit_data():
    fruits = []
    number_of_items = int(input("Enter number of fruit items: "))
 
    for i in range(number_of_items):
        print(f"\nFruit item {i + 1}:")
        name = input("Fruit name: ")
        unit_price = float(input("Unit price (TK): "))
        quantity = int(input("Quantity (KG): "))
        total_price = unit_price * quantity
        fruits.append([name, unit_price, quantity, total_price])
 
    return fruits
 
def save_to_csv(fruits, filename="fruits_inventory.csv"):
    header = ["Fruit Name", "Unit Price(TK)", "Quantity(KG)", "Total Price(TK)"]
 
    with open(filename, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerows(fruits)
 
    print(f"\nData saved into {filename}")
 
def print_from_csv(filename="fruits_inventory.csv"):
    print("\n--- Fruits Inventory Summary ---")
 
    with open(filename, mode="r") as file:
        reader = csv.reader(file)
        for row in reader:
            print(", ".join(row))
 
if __name__ == "__main__":
    fruits_data = get_fruit_data()
    save_to_csv(fruits_data)
    print_from_csv()
