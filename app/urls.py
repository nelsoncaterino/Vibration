from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    #path('podcast/', views.podcast, name='podcast'),
    path('contact/', views.contact, name='contact'),
    path('djvision/', views.djvision, name='djvision'),
    path('player/<slug:slug>/', views.player_detail, name='player_detail'),
    

   ]