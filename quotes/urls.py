from django.urls import path
from . import views

urlpatterns = [
    path('', views.main, name='main'),
    path('author/<int:author_id>/', views.author_detail, name='author_detail'),
    path('add-author/', views.add_author, name='add_author'),
    path('add-quote/', views.add_quote, name='add_quote'),
    path('tag/<str:tag_name>/', views.quotes_by_tag, name='quotes_by_tag'),
]
