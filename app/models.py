from django.db import models

class Client(models.Model):
    name = models.CharField(max_length=40)
    phone = models.IntegerField()
    email = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Order (models.Model):
    items = models.TextField()
    date = models.DateField()
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    client = models.ForeignKey(Client, on_delete=models.CASCADE)

    def __str__(self):
        return f"Заказ от {self.date} на {self.total_amount}"