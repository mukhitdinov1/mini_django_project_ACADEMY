from django.urls import path
from .views import home_view
from .views import teachers_list
urlpatterns= [
    path('home/',home_view,name='home'),
    path('teachers/',teachers_list,name='teachers_list')
]