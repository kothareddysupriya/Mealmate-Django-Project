from django.db import models

class Customer(models.Model):
    username = models.CharField(max_length=50)
    password = models.CharField(max_length=50)
    email = models.EmailField()
    mobile = models.CharField(max_length=15)
    address = models.TextField()

    def __str__(self):
        return self.username

class Restaurant(models.Model):
    name = models.CharField(max_length=50)
    picture = models.URLField(max_length=200, default='https://placeholder.com')
    cuisine = models.CharField(max_length=200)
    rating = models.FloatField()

    def __str__(self):
        return self.name

class Item(models.Model):
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='items')
    name = models.CharField(max_length=50)
    description = models.CharField(max_length=200)
    price = models.FloatField()
    is_veg = models.BooleanField(default=True)
    picture = models.URLField(max_length=200, default='https://placeholder.com')

    def __str__(self):
        return self.name

class Cart(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='cart')
    items = models.ManyToManyField(Item, related_name='carts')

    def total_price(self):
        return sum(item.price for item in self.items.all())

    def __str__(self):
        return f"Cart for {self.customer.username}"
