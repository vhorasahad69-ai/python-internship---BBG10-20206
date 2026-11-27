def process_order(order):
    try:
        item = order["item"]
        price = order["price"]

    except keyError as e:
        print("Error: Missing key", e)

    else:
        print("Item:" item)
        print("Price:", price)

    finally:
        print("Processing complete")

print("\n6. Process Order")
process_order({"item":"Mobile"})
