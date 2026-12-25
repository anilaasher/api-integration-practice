import time
import random

warehouse_stock = {"Blue jumper": 10, "Red scarf": 10, "Grey hat": 10}

def get_sale_from_till():
    # Pretend till: picks a random sale
    items = ["Blue jumper", "Red scarf", "Grey hat"]
    return {"product": random.choice(items), "quantity": random.randint(1, 3)}

def change_for_warehouse(sale):
    return {"item_name": sale["product"], "remove": sale["quantity"]}

def send_to_warehouse(update):
    item = update["item_name"]
    if warehouse_stock[item] >= update["remove"]:                              # NEW
        warehouse_stock[item] = warehouse_stock[item] - update["remove"]
        print("Warehouse stock now:", warehouse_stock)
    else:                                                                      # NEW
        print("WARNING: not enough", item, "in the warehouse!")               # NEW

while True:
    sale = get_sale_from_till()
    print("Got sale:", sale)

    update = change_for_warehouse(sale)
    print("Send to warehouse:", update)
    send_to_warehouse(update)

    time.sleep(5)   # wait 5 seconds (in real life: 3600 = 1 hour)