from django.urls import path
from .views import Advocate_list, Advocate_detail
urlpatterns = [
    path('', Advocate_list, name='Advocate_list'),
    path('advocate/', Advocate_list), 
    path('advocate/<str:username>/', Advocate_detail, name='Advocate_detail'),

]