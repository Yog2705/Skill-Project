from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('role/<int:role_id>/', views.role_detail, name='role_detail'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('my-skills/', views.my_skills, name='my_skills'),

]
