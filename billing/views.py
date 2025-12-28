from django.shortcuts import render, get_object_or_404, redirect
from django.db import transaction

from .models import (
    Customer,
    Product,
    Denomination,
    Purchase,
    PurchaseItem,
    BalanceDenomination,
)

from .services import (
    calculate_product_amount,
    calculate_bill_totals,
    calculate_balance_amount,
    calculate_balance_denominations,
)

from .email_utils import send_invoice_email_async


# -------------------------------------------------
# PAGE 1 – BILLING PAGE
# -------------------------------------------------
def billing_page(request):
    products = Product.objects.all()
    denominations = Denomination.objects.all().order_by("-value")

    if request.method == "POST":
        customer_email = request.POST.get("customer_email")
        paid_amount = float(request.POST.get("paid_amount"))

        
        customer, _ = Customer.objects.get_or_create(email=customer_email)

        purchased_items = []

        # ----------------------------------
        # Calculate product totals (USING SERVICES)
        # ----------------------------------
        for product in products:
            qty = request.POST.get(f"qty_{product.id}")

            if qty and int(qty) > 0:
                qty = int(qty)

                price_wo_tax, tax, total = calculate_product_amount(
                    product.unit_price,
                    qty,
                    product.tax_percentage
                )

                purchased_items.append({
                    "product": product,
                    "quantity": qty,
                    "unit_price": product.unit_price,
                    "price_without_tax": price_wo_tax,
                    "tax_amount": tax,
                    "total_price": total,
                })

        # ----------------------------------
        # Bill totals
        # ----------------------------------
        total_without_tax, total_tax, net_price = calculate_bill_totals(purchased_items)
        balance_amount = calculate_balance_amount(paid_amount, net_price)

        # ----------------------------------
        # Save to DB (atomic)
        # ----------------------------------
        with transaction.atomic():
            purchase = Purchase.objects.create(
                customer=customer,
                total_price_without_tax=total_without_tax,
                total_tax_amount=total_tax,
                net_price=net_price,
                paid_amount=paid_amount,
                balance_amount=balance_amount,
            )

            for item in purchased_items:
                PurchaseItem.objects.create(
                    purchase=purchase,
                    product=item["product"],
                    quantity=item["quantity"],
                    unit_price=item["unit_price"],
                    purchase_price=item["price_without_tax"],
                    tax_amount=item["tax_amount"],
                    total_price=item["total_price"],
                )

            
                product = item["product"]
                product.available_stock -= item["quantity"]
                product.save()

            # ----------------------------------
            # Balance denomination calculation
            # ----------------------------------
            denom_results = calculate_balance_denominations(balance_amount)

            for d in denom_results:
                BalanceDenomination.objects.create(
                    purchase=purchase,
                    denomination_value=d["denomination_value"],
                    count=d["count"],
                )

                denom_obj = Denomination.objects.get(value=d["denomination_value"])
                denom_obj.available_count -= d["count"]
                denom_obj.save()

        # ----------------------------------
        # Send invoice email (ASYNC)
        # ----------------------------------
        email_message = f"""
Invoice Summary

Total (without tax): {total_without_tax}
Tax Amount: {total_tax}
Net Price: {net_price}
Paid Amount: {paid_amount}
Balance Amount: {balance_amount}

Thank you for your purchase!
"""
        send_invoice_email_async(
            to_email=customer.email,
            subject="Your Purchase Invoice",
            message=email_message,
        )

        return redirect("billing:bill_result", purchase_id=purchase.id)

    return render(
        request,
        "billing/billing_page.html",
        {
            "products": products,
            "denominations": denominations,
        },
    )


# -------------------------------------------------
# PAGE 2 – BILL RESULT
# -------------------------------------------------
def bill_result(request, purchase_id):
    purchase = get_object_or_404(Purchase, id=purchase_id)

    return render(
        request,
        "billing/bill_result.html",
        {
            "purchase": purchase,
            "items": purchase.items.all(),
            "balance_denoms": purchase.balance_denominations.all(),
        },
    )


# -------------------------------------------------
# CUSTOMER LIST
# -------------------------------------------------
def customer_list(request):
    customers = Customer.objects.all()
    return render(request, "billing/customer_list.html", {"customers": customers})


# -------------------------------------------------
# CUSTOMER PURCHASE HISTORY
# -------------------------------------------------
def customer_purchases(request, customer_id):
    customer = get_object_or_404(Customer, id=customer_id)
    purchases = customer.purchases.all().order_by("-created_at")

    return render(
        request,
        "billing/purchase_history.html",
        {
            "customer": customer,
            "purchases": purchases,
        },
    )


# -------------------------------------------------
# PURCHASE ITEMS
# -------------------------------------------------
def purchase_items(request, purchase_id):
    purchase = get_object_or_404(Purchase, id=purchase_id)

    return render(
        request,
        "billing/purchase_items.html",
        {
            "purchase": purchase,
            "items": purchase.items.all(),
        },
    )
