from django.urls import path
from . import views


app_name = 'quotes'
urlpatterns = [
    path('', views.main, name='root'),
    path('author/<int:author_id>', views.author, name='author'),
    path('<int:page>', views.main, name='root_paginate'),
    path("add-author/", views.add_author, name="add_author"),
    path("add-quote/", views.add_quote, name="add_quote"),



]
