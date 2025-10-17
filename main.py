from pyscript import display 

# String Data type
restaurant_name="Casa Di Cuore"
owner="Mhianne Velasco"

# Int Data type
year_since="2025"

# Float Data type
tax_rate=0.08

# Float Data type
delivery= True
dine_in= True
TakeOut= False

# List Data type
product_name= ["Polenta", "Pizza Napoletana", "Ribollita", "Risotto", "Bruschetta", "Focaccia", "Lasagna", "Bottarga", "Baccala", "Vitello Tonnato", "Canederli", "Fritto Misto", "Caprese", "Bistecca Fiorentina", "Arancini", "Minestrone", "Carpaccio", "Cacio e Pepe", "Gnocchi", "Spaghetti"]

# Tuple Data type
business_hours=("9:00AM", "10:00PM")

# Dictionary Data type
menu= {
    "Polenta": 500,
    "Pizza Napoletana": 580,
    "Ribollita": 460,
    "Risotto": 500, 
    "Bruschetta": 530, 
    "Focaccia": 540, 
    "Lasagna": 500, 
    "Bottarga": 430, 
    "Baccala": 400, 
    "Vitello Tonnato": 560, 
    "Canederli": 600, 
    "Fritto Misto": 615, 
    "Caprese": 612, 
    "Bistecca Fiorentina": 700, 
    "Arancini": 750, 
    "Minestrone": 800, 
    "Carpaccio": 850, 
    "Cacio e Pepe": 730, 
    "Gnocchi": 800,
    "Spaghetti": 730
}

# Set Data type
display(restaurant_name, target="name1")
display(f"Owner: {owner}", target="owner")
display(f"Since {year_since}", target="since")
display(f"Menu Pricelist", target="heading1")
display(f"Opening hours {business_hours}", target="openingHours")

display(product_name[0], target="prod1")
display(f"P{menu ['Polenta']:.2f}", target="price1")

display(product_name[1], target="prod2")
display(f"P{menu ['Pizza Napoletana']:.2f}", target="price2")

display(product_name[2], target="prod3")
display(f"P{menu ['Ribollita']:.2f}", target="price3")

display(product_name[3], target="prod4")
display(f"P{menu ['Risotto']:.2f}", target="price4")

display(product_name[4], target="prod5")
display(f"P{menu ['Bruschetta']:.2f}", target="price5")

display(product_name[5], target="prod6")
display(f"P{menu ['Focaccia']:.2f}", target="price6")

display(product_name[6], target="prod7")
display(f"P{menu ['Lasagna']:.2f}", target="price7")

display(product_name[7], target="prod8")
display(f"P{menu ['Bottarga']:.2f}", target="price8")

display(product_name[8], target="prod9")
display(f"P{menu ['Baccala']:.2f}", target="price9")

display(product_name[9], target="prod10")
display(f"P{menu ['Vitello Tonnato']:.2f}", target="price10")

display(product_name[10], target="prod11")
display(f"P{menu ['Canederli']:.2f}", target="price11")

display(product_name[11], target="prod12")
display(f"P{menu ['Fritto Misto']:.2f}", target="price12")

display(product_name[12], target="prod13")
display(f"P{menu ['Caprese']:.2f}", target="price13")

display(product_name[13], target="prod14")
display(f"P{menu ['Bistecca Fiorentina']:.2f}", target="price14")

display(product_name[14], target="prod15")
display(f"P{menu ['Arancini']:.2f}", target="price15")

display(product_name[15], target="prod16")
display(f"P{menu ['Minestrone']:.2f}", target="price16")

display(product_name[16], target="prod17")
display(f"P{menu ['Carpaccio']:.2f}", target="price17")

display(product_name[17], target="prod18")
display(f"P{menu ['Cacio e Pepe']:.2f}", target="price18")

display(product_name[18], target="prod19")
display(f"P{menu ['Gnocchi']:.2f}", target="price19")

display(product_name[19], target="prod20")
display(f"P{menu ['Spaghetti']:.2f}", target="price20")