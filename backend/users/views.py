from django.db.models import Q
from django.shortcuts import render, redirect
from .models import UserProfile
from products.models import Product


# Landing page
def home(request):
    return render(request, "users/home.html")


# Register page
def register(request):

    if request.method == "POST":

        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        password = request.POST.get("password")

        UserProfile.objects.create(
            name=name,
            email=email,
            phone=phone,
            password=password
        )

        return redirect("/users/login/")

    return render(request, "users/register.html")


# Login page
def login_view(request):

    if request.method == "POST":

        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            user = UserProfile.objects.get(email=email, password=password)

            request.session["user_id"] = user.id
            return redirect("/users/dashboard/")

        except UserProfile.DoesNotExist:
            return render(request, "users/login.html", {
                "error": "Invalid email or password"
            })

    return render(request, "users/login.html")
# Dashboard page


def dashboard(request):

    user_id = request.session.get("user_id")

    if not user_id:
        return redirect("/users/login/")

    user = UserProfile.objects.get(id=user_id)

    query = request.GET.get("q")
    products = None

    if query:

        # try exact match first
        products = Product.objects.filter(name__iexact=query)

        # if no exact product found, do partial search
        if not products:
            products = Product.objects.filter(name__icontains=query)

        # calculate best deal
        for product in products:

            amazon = float(product.amazon_price)
            flipkart = float(product.flipkart_price)

            if amazon < flipkart:
                product.best = "Amazon"
                product.save_amount = flipkart - amazon
            else:
                product.best = "Flipkart"
                product.save_amount = amazon - flipkart

    return render(request, "users/dashboard.html", {
    "user": user,
    "products": products,
    "query": query
})
    
def logout_view(request):
     
    request.session.flush()
    return redirect("/users/login/")