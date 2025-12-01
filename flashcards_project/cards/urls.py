from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('quiz/', views.quiz_start, name='quiz_start'),
    path('quiz/<int:page>/', views.quiz_question, name='quiz_question'),
    path('add/', views.add_card, name='add_card'),
    path('edit/<int:pk>/', views.edit_card, name='edit_card'),
    path('delete/<int:pk>/', views.delete_card, name='delete_card'),
]
