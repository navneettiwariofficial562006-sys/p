
# shopping cart and lambda


def calculate_total(*price, discount=10, tax=5):
    
    # Step 1: Calculate subtotal
    subtotal = sum(price)
    
    # Step 2: Apply discount
    discount_amount = subtotal * (discount / 100)
    subtotal_after_discount = subtotal - discount_amount
    
    # Step 3: Apply tax
    tax_amount = subtotal_after_discount * (tax / 100)
    total = subtotal_after_discount + tax_amount
    
    # Step 4: Extra 5% discount if total > 100
    extra_discount = lambda amount: amount - (amount * 0.05)
    
    if total > 100:
        print("extra 5% discount applies!")
        total = extra_discount(total)
    
    return round(total, 2)


print("___shopping cart system___")
total_price = calculate_total(20, 40, 50, discount=10, tax=5)
print("final total:", total_price)
