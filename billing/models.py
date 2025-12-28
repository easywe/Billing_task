from django.db import models
from django.core.validators import MinValueValidator


class Customer(models.Model):

    email = models.EmailField(unique=True)
    name = models.CharField(max_length=100, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Customer"
        verbose_name_plural = "Customer"

    def __str__(self):
        return self.email



class Product(models.Model):
    
    product_id = models.CharField(
        max_length=20,
        unique=True
    )
    name = models.CharField(
        max_length=100
    )
    available_stock = models.PositiveIntegerField(
        validators=[MinValueValidator(0)]
    )
    unit_price = models.FloatField(
        validators=[MinValueValidator(0.0)]
    )
    tax_percentage = models.FloatField(
        validators=[MinValueValidator(0.0)]
    )

    class Meta:
        verbose_name = "Product"
        verbose_name_plural = "Product"

    def __str__(self):
        return f"{self.name} ({self.product_id})"



class Denomination(models.Model):
  
    value = models.PositiveIntegerField(unique=True)
    available_count = models.PositiveIntegerField(
        validators=[MinValueValidator(0)]
    )

    class Meta:
        verbose_name = "Denomination"
        verbose_name_plural = "Denomination"

    def __str__(self):
        return str(self.value)



class Purchase(models.Model):

    customer = models.ForeignKey(
        Customer,
        on_delete=models.PROTECT,
        related_name="purchases"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    total_price_without_tax = models.FloatField(
        validators=[MinValueValidator(0.0)]
    )
    total_tax_amount = models.FloatField(
        validators=[MinValueValidator(0.0)]
    )
    net_price = models.FloatField(
        validators=[MinValueValidator(0.0)]
    )
    paid_amount = models.FloatField(
        validators=[MinValueValidator(0.0)]
    )
    balance_amount = models.FloatField()

    class Meta:
        verbose_name = "Purchase"
        verbose_name_plural = "Purchase"

    def __str__(self):
        return f"Invoice #{self.id} - {self.customer.email}"



class PurchaseItem(models.Model):

    purchase = models.ForeignKey(
        Purchase,
        on_delete=models.CASCADE,
        related_name="items"
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT
    )
    quantity = models.PositiveIntegerField(
        validators=[MinValueValidator(1)]
    )
    unit_price = models.FloatField(
        validators=[MinValueValidator(0.0)]
    )
    purchase_price = models.FloatField(
        validators=[MinValueValidator(0.0)]
    )
    tax_amount = models.FloatField(
        validators=[MinValueValidator(0.0)]
    )
    total_price = models.FloatField(
        validators=[MinValueValidator(0.0)]
    )

    class Meta:
        verbose_name = "Purchase Item"
        verbose_name_plural = "Purchase Item"

    def __str__(self):
        return f"{self.product.name} - Qty {self.quantity}"



class BalanceDenomination(models.Model):
   
    purchase = models.ForeignKey(
        Purchase,
        on_delete=models.CASCADE,
        related_name="balance_denominations"
    )
    denomination_value = models.PositiveIntegerField()
    count = models.PositiveIntegerField(
        validators=[MinValueValidator(1)]
    )

    class Meta:
        verbose_name = "Balance Denomination"
        verbose_name_plural = "Balance Denomination"

    def __str__(self):
        return f"{self.denomination_value} x {self.count}"
