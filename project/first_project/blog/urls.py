from django.urls import path
from blog import views

urlpatterns = [
    path('',views.index),
    path('gamepage',views.PatternForGames),
    path('game1', views.GamePlaceholder)
]