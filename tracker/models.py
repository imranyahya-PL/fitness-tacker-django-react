from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import date

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    daily_step_goal = models.IntegerField(default=10000)
    daily_calorie_goal = models.IntegerField(default=2000)
    daily_water_goal = models.IntegerField(default=8)
    dark_mode = models.BooleanField(default=False)
    last_water_reminder = models.DateTimeField(null=True, blank=True)
    
    def __str__(self):
        return f"{self.user.username}'s Profile"

class Workout(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='workouts')
    exercise_name = models.CharField(max_length=200)
    duration = models.IntegerField(help_text="Duration in minutes")
    calories_burned = models.IntegerField()
    notes = models.TextField(blank=True, null=True)
    date = models.DateField(default=date.today)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-date', '-created_at']
    
    def __str__(self):
        return f"{self.exercise_name} - {self.date}"

class Meal(models.Model):
    MEAL_TYPES = [
        ('breakfast', 'Breakfast'),
        ('lunch', 'Lunch'),
        ('dinner', 'Dinner'),
        ('snack', 'Snack'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='meals')
    meal_name = models.CharField(max_length=200)
    meal_type = models.CharField(max_length=20, choices=MEAL_TYPES)
    calories = models.IntegerField()
    carbs = models.FloatField(help_text="Carbohydrates in grams")
    protein = models.FloatField(help_text="Protein in grams")
    fats = models.FloatField(help_text="Fats in grams")
    date = models.DateField(default=date.today)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-date', '-created_at']
    
    def __str__(self):
        return f"{self.meal_name} - {self.meal_type} - {self.date}"

class StepCount(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='step_counts')
    steps = models.IntegerField()
    date = models.DateField(default=date.today)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-date', '-created_at']
        unique_together = ['user', 'date']
    
    def __str__(self):
        return f"{self.user.username} - {self.steps} steps - {self.date}"

class WaterIntake(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='water_intakes')
    glasses = models.IntegerField(default=1)
    date = models.DateField(default=date.today)
    time = models.TimeField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-date', '-created_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.glasses} glasses - {self.date}"
