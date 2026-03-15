from django.shortcuts import render
from django.http import JsonResponse
from django.db.models import Q
from .models import Product

def search_suggestions(request):
    query = request.GET.get("q")

    if query:
        products = Product.objects.filter(name__icontains=query)[:5]
        results = list(products.values_list("name", flat=True))
    else:
        results = []

    return JsonResponse(results, safe=False)

# Create your views here.
