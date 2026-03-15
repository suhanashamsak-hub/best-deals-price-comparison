from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=200)
    amazon_price = models.FloatField()
    flipkart_price = models.FloatField()

    amazon_link = models.URLField()
    flipkart_link = models.URLField()

    image = models.ImageField(upload_to="products/", null=True, blank=True)

    def __str__(self):
        return self.name