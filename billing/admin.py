from django.contrib import admin
from .models import (
    Customer,
    Product,
    Denomination,
    Purchase,
    PurchaseItem,
    BalanceDenomination,
)


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ("email", "name", "created_at")
    search_fields = ("email",)
    ordering = ("-created_at",)



@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        "product_id",
        "name",
        "available_stock",
        "unit_price",
        "tax_percentage",
    )
    search_fields = ("product_id", "name")
    list_filter = ("tax_percentage",)
    ordering = ("name",)



@admin.register(Denomination)
class DenominationAdmin(admin.ModelAdmin):
    list_display = ("value", "available_count")
    ordering = ("-value",)


class PurchaseItemInline(admin.TabularInline):
    model = PurchaseItem
    extra = 0
    readonly_fields = (
        "product",
        "quantity",
        "unit_price",
        "purchase_price",
        "tax_amount",
        "total_price",
    )



class BalanceDenominationInline(admin.TabularInline):
    model = BalanceDenomination
    extra = 0
    readonly_fields = ("denomination_value", "count")


@admin.register(Purchase)
class PurchaseAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "customer",
        "net_price",
        "paid_amount",
        "balance_amount",
        "created_at",
    )
    list_filter = ("created_at",)
    search_fields = ("customer__email",)
    readonly_fields = (
        "customer",
        "total_price_without_tax",
        "total_tax_amount",
        "net_price",
        "paid_amount",
        "balance_amount",
        "created_at",
    )

    inlines = [
        PurchaseItemInline,
        BalanceDenominationInline,
    ]

    ordering = ("-created_at",)



@admin.register(PurchaseItem)
class PurchaseItemAdmin(admin.ModelAdmin):
    list_display = (
        "purchase",
        "product",
        "quantity",
        "unit_price",
        "total_price",
    )
    search_fields = ("product__name",)



@admin.register(BalanceDenomination)
class BalanceDenominationAdmin(admin.ModelAdmin):
    list_display = ("purchase", "denomination_value", "count")
