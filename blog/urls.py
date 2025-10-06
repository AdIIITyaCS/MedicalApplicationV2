from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    # Blog listing pages
    path('', views.post_list, name='post_list'),
    path('category/<slug:slug>/', views.category_posts, name='category_posts'),
    
    # Blog post detail
    path('post/<slug:slug>/', views.post_detail, name='post_detail'),
    
    # Blog management for doctors
    path('my-posts/', views.my_posts, name='my_posts'),
    path('create/', views.post_create, name='post_create'),
    path('edit/<slug:slug>/', views.post_edit, name='post_edit'),
]