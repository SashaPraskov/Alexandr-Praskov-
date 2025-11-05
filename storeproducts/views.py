from django.shortcuts import render, HttpResponse

# Create your views here.
def index(request):
    return render(request, 'storeproducts/index.html')
def products(request):
    return render(request, 'storeproducts/products.html')
