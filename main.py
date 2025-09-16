from pyscript import display
# Restaurant Order System using Python Data Types

# String data type
restaurant_name = "Curry House 🏠🍛"
owner_name = "Sahilpreet Dhaliwal"

# Integer data type
year_since = 2024

# Float data type
tax_rate = 0.09  # 8% tax

# Boolean data type
has_delivery = True
is_dine_in = True
is_takeaway = False

# List data type
product_names = ["Butter Chicken", "Chicken Curry", "Paneer Tikka"]
beverages = ["Samosa", "Naan Bread"]


# Tuple data type
business_hours = ("7:00 AM", "10:00 PM")

# Dictionary data type
menu = {
    "Butter Chicken": 250.00,
    "Chicken Curry": 200.00,
    "Paneer Tikka": 180.00,
    "Samosa": 40.00,
    "Naan Bread": 50.00
}

# Stock data type (list for each product)
stocks = [25, 15, 10, 25, 35]  # updated stock values


# Displaying restaurant information
display(restaurant_name, target="name1")
display(f"Owner: {owner_name}", target="owner")
display(f"Since {year_since}", target="since")
display(f"Menu Pricelist", target="heading1")

# Display menu items
display(product_names[0], target="prod1")
display(f"₱{menu[product_names[0]]:.2f}", target="price1")
display(f"{stocks[0]} pcs", target="stock1")
display(product_names[1], target="prod2")
display(f"₱{menu[product_names[1]]:.2f}", target="price2")
display(f"{stocks[1]} pcs", target="stock2")
display(product_names[2], target="prod3")
display(f"₱{menu[product_names[2]]:.2f}", target="price3")
display(f"{stocks[2]} pcs", target="stock3")
display(beverages[0], target="prod4")
display(f"₱{menu[beverages[0]]:.2f}", target="price4")
display(f"{stocks[3]} pcs", target="stock4")
display(beverages[1], target="prod5")
display(f"₱{menu[beverages[1]]:.2f}", target="price5")
display(f"{stocks[4]} pcs", target="stock5")


# Display additional information
display(f"Open: {business_hours[0]} - {business_hours[1]}", target="openingHours")


# Display order type
display(f"Dine-in Available", target="orderType")
