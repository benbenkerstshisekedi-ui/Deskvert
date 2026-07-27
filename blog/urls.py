from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('actualites/', views.news_list, name='news_list'),
    path('article/<slug:slug>/', views.article_detail, name='article_detail'),
    path('a-propos/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
]
