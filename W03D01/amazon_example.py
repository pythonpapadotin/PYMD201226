# Ecommerce App

# Amazon

class Product:
    def __init__(self, price, title):
        self.price = price
        self.title = title


rebook_shoe = Product('$64', 'Rebook Running Shoe ProX1')

yoga_mat = Product('$122', 'Yoga Mat for Home Use')

list_of_prod = [rebook_shoe, yoga_mat]

# home page

for prod in list_of_prod:
    print(prod.title, prod.price)