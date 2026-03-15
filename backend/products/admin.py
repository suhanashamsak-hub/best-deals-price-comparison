from django.contrib import admin
from .models import Product

admin.site.site_header = "BEST DEALS ADMIN"
admin.site.site_title = "Best Deals Admin"
admin.site.index_title = "Admin Dashboard"

admin.site.register(Product)