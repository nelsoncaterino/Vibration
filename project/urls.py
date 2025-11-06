from django.contrib import admin
from django.urls import path, include


urlpatterns = [
    path('', include('app.urls')),
    path('admin/', admin.site.urls),
    #path('podcast/<int:podcast_id>/', views.episode_detail, name='podcast_detail'),
    

]
