from django.urls import path
from .views import home_view, teachers_list,course_detail,application_view

urlpatterns= [
    path('home/',home_view,name='home'),
    path('teachers/',teachers_list,name='teachers_list'),
    path('course_detail/<int:pk>/',course_detail,name='course_detail'),
    path('application_form/',application_view,name='application_form')
]