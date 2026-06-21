from django.urls import path 
from django.shortcuts import render 
 
def home_view(request): 
    return render(request, 'index.html') 
 
urlpatterns = [ 
    path('', home_view, name='home'), 
] 
