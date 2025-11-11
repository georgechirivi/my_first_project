"""
¿Cómo se definen las vistas en Django?
Las vistas en Django se encargan de buscar datos y devolverlos al template. 
Una vista se define como un método que recibe un request y retorna una response. 
Usaremos render para pasar el request y el template a la vista.
"""

from django.shortcuts import render

def myView(request):
    car_list = [{'title': 'BMW'}, {'title': 'Mazda'}]
    context = {'car_list': car_list}
    return render(request, 'myFirstApp/carlist.html', context)

from django.shortcuts import render

# Create your views here.
def my_view(request):
    car_list = [
        {"title": "BMW"},
        {"title": "Mazda"}
    ]
    context = {
        "car_list": car_list
    }
    
    return render(request, "my_first_app/car_list.html", context)
