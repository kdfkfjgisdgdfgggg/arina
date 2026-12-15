from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('post/<int:post_id>/', views.post, name='post'),
    path('guestbook/', views.guestbook, name='guestbook'),
]
