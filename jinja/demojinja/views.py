from django.shortcuts import render

# Create your views here.
def django_page(request):
    return render(request,"index1.html",{"name":"Prachi"})
def jinja_page(request):
    return render(request,"dashboard.jinja",{"name":"AAABBBBS"})
    


