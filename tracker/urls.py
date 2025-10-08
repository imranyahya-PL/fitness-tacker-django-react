from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard_view, name='dashboard'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('workouts/', views.workouts_view, name='workouts'),
    path('diet/', views.diet_view, name='diet'),
    path('steps/', views.steps_view, name='steps'),
    path('water/', views.water_view, name='water'),
    path('history/', views.history_view, name='history'),
    path('settings/', views.settings_view, name='settings'),
    path('workouts/delete/<int:pk>/', views.delete_workout, name='delete_workout'),
    path('diet/delete/<int:pk>/', views.delete_meal, name='delete_meal'),
]
