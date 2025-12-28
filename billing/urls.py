from django.urls import path
from . import views

app_name = "billing"

urlpatterns = [
    
    path("", views.billing_page, name="billing_page"),
    path("bill/<int:purchase_id>/", views.bill_result, name="bill_result"),
    path("customers/", views.customer_list, name="customer_list"),
    path(
        "customers/<int:customer_id>/purchases/",
        views.customer_purchases,
        name="customer_purchases"
    ),
    path(
        "purchase/<int:purchase_id>/items/",
        views.purchase_items,
        name="purchase_items"
    ),
]
