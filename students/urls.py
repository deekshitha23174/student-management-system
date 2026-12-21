from django.urls import path
from . import views
urlpatterns = [
    path('login/',views.login,name='login'),
    path('',views.register,name='register'),
     path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.student_logout, name='logout'),
    path('profile/', views.profile, name='profile'),
    path('my-courses/', views.my_courses, name='my_courses'),
    path('attendance/', views.attendance, name='attendance'),
]
