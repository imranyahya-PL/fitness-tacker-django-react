from django.contrib import admin
from .models import UserProfile, Workout, Meal, StepCount, WaterIntake

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'daily_step_goal', 'daily_calorie_goal', 'daily_water_goal', 'dark_mode']
    search_fields = ['user__username']

@admin.register(Workout)
class WorkoutAdmin(admin.ModelAdmin):
    list_display = ['user', 'exercise_name', 'duration', 'calories_burned', 'date']
    list_filter = ['date', 'user']
    search_fields = ['user__username', 'exercise_name']
    date_hierarchy = 'date'

@admin.register(Meal)
class MealAdmin(admin.ModelAdmin):
    list_display = ['user', 'meal_name', 'meal_type', 'calories', 'date']
    list_filter = ['meal_type', 'date', 'user']
    search_fields = ['user__username', 'meal_name']
    date_hierarchy = 'date'

@admin.register(StepCount)
class StepCountAdmin(admin.ModelAdmin):
    list_display = ['user', 'steps', 'date']
    list_filter = ['date', 'user']
    search_fields = ['user__username']
    date_hierarchy = 'date'

@admin.register(WaterIntake)
class WaterIntakeAdmin(admin.ModelAdmin):
    list_display = ['user', 'glasses', 'date', 'time']
    list_filter = ['date', 'user']
    search_fields = ['user__username']
    date_hierarchy = 'date'
