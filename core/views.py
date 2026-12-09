from django.shortcuts import render
from django.http import HttpResponse

html_base = """""
<h1>Mi web personal</h1>
<ul>
    <li><a href="/">Portadas</a></li>
    <li><a href="/about/">About</a></li>
    <li><a href="/portfolio/">Portfolio</a></li>
    <li><a href="/contact/">Contact</a></li>
</ul>
"""""



# Create your views here.

def home(request):
    return render(request, "core/home.html")

def about(request):
    return render(request, "core/about.html")

def portfolio(request):
    return render(request, "core/portfolio.html")

def contact(request):
    return render(request, "core/contacto.html")