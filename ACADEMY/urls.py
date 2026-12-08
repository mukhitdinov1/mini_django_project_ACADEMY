from django.urls import path
from .views import home_view, teachers_list,course_detail

urlpatterns= [
    path('home/',home_view,name='home'),
    path('teachers/',teachers_list,name='teachers_list'),
    path('course_detail/<int:pk>/',course_detail,name='course_detail')
]