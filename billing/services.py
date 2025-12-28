from .models import Denomination



def calculate_product_amount(unit_price, quantity, tax_percentage):
   
    price_without_tax = unit_price * quantity
    tax_amount = price_without_tax * (tax_percentage / 100)
    total_price = price_without_tax + tax_amount

    return price_without_tax, tax_amount, total_price



def calculate_bill_totals(purchased_items):
   
    total_without_tax = 0
    total_tax = 0

    for item in purchased_items:
        total_without_tax += item["price_without_tax"]
        total_tax += item["tax_amount"]

    net_price = total_without_tax + total_tax

    return total_without_tax, total_tax, net_price


def calculate_balance_amount(paid_amount, net_price):
   
    return paid_amount - net_price



def calculate_balance_denominations(balance_amount):

    balance_amount = int(balance_amount)
    denomination_result = []

    denominations = Denomination.objects.all().order_by("-value")

    for denom in denominations:
        if balance_amount <= 0:
            break

        needed = balance_amount // denom.value
        used = min(needed, denom.available_count)

        if used > 0:
            denomination_result.append({
                "denomination_value": denom.value,
                "count": used
            })

            balance_amount -= used * denom.value

    return denomination_result
