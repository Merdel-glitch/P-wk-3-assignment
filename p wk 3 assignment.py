#Create a function named calculate_discount(price, discount_percent) 

def calculate_discount(price, discount_percent):
    #let original price be 80

    # Check if the discount percentage is 20% or higher
    if discount_percent >= 20:
        # Calculate the discount amount and subtract it from the original price
        discount_amount = price * (discount_percent / 100)

        final_price = price - discount_amount
        return final_price
    else:
        # If the discount is less than 20%, return the original price
        return price

# Example usage:
original_price = 80
discount_percent = 20  
final_price = calculate_discount(original_price, discount_percent)

print (f"The final price after a {discount_percent}% discount is ${final_price:.2f}" )


