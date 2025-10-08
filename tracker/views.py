from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import messages
from django.db.models import Sum, Count
from django.utils import timezone
from datetime import datetime, date, timedelta
from .models import UserProfile, Workout, Meal, StepCount, WaterIntake
import json

def signup_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            UserProfile.objects.create(user=user)
            login(request, user)
            messages.success(request, 'Account created successfully!')
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    
    return render(request, 'tracker/signup.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {username}!')
                return redirect('dashboard')
    else:
        form = AuthenticationForm()
    
    return render(request, 'tracker/login.html', {'form': form})

@login_required
def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('login')

@login_required
def dashboard_view(request):
    today = date.today()
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    
    workouts_today = Workout.objects.filter(user=request.user, date=today)
    total_calories_burned = workouts_today.aggregate(Sum('calories_burned'))['calories_burned__sum'] or 0
    
    meals_today = Meal.objects.filter(user=request.user, date=today)
    total_calories_consumed = meals_today.aggregate(Sum('calories'))['calories__sum'] or 0
    
    step_count_today = StepCount.objects.filter(user=request.user, date=today).first()
    steps_today = step_count_today.steps if step_count_today else 0
    
    water_today = WaterIntake.objects.filter(user=request.user, date=today)
    total_water = water_today.aggregate(Sum('glasses'))['glasses__sum'] or 0
    
    last_7_days = [today - timedelta(days=i) for i in range(6, -1, -1)]
    workout_data = []
    for day in last_7_days:
        daily_cal = Workout.objects.filter(user=request.user, date=day).aggregate(Sum('calories_burned'))['calories_burned__sum'] or 0
        workout_data.append(daily_cal)
    
    context = {
        'profile': profile,
        'total_calories_burned': total_calories_burned,
        'total_calories_consumed': total_calories_consumed,
        'steps_today': steps_today,
        'total_water': total_water,
        'workouts_count': workouts_today.count(),
        'meals_count': meals_today.count(),
        'workout_labels': [day.strftime('%a') for day in last_7_days],
        'workout_data': json.dumps(workout_data),
        'step_progress': min(int((steps_today / profile.daily_step_goal) * 100), 100) if profile.daily_step_goal > 0 else 0,
        'water_progress': min(int((total_water / profile.daily_water_goal) * 100), 100) if profile.daily_water_goal > 0 else 0,
        'calorie_progress': min(int((total_calories_consumed / profile.daily_calorie_goal) * 100), 100) if profile.daily_calorie_goal > 0 else 0,
    }
    
    return render(request, 'tracker/dashboard.html', context)

@login_required
def workouts_view(request):
    if request.method == 'POST':
        exercise_name = request.POST.get('exercise_name')
        duration = request.POST.get('duration')
        calories_burned = request.POST.get('calories_burned')
        notes = request.POST.get('notes', '')
        workout_date = request.POST.get('date', date.today())
        
        Workout.objects.create(
            user=request.user,
            exercise_name=exercise_name,
            duration=duration,
            calories_burned=calories_burned,
            notes=notes,
            date=workout_date
        )
        messages.success(request, 'Workout logged successfully!')
        return redirect('workouts')
    
    workouts = Workout.objects.filter(user=request.user)[:20]
    today = date.today()
    today_workouts = Workout.objects.filter(user=request.user, date=today)
    total_calories_today = today_workouts.aggregate(Sum('calories_burned'))['calories_burned__sum'] or 0
    
    context = {
        'workouts': workouts,
        'total_calories_today': total_calories_today,
        'today': today,
    }
    
    return render(request, 'tracker/workouts.html', context)

@login_required
def diet_view(request):
    if request.method == 'POST':
        meal_name = request.POST.get('meal_name')
        meal_type = request.POST.get('meal_type')
        calories = request.POST.get('calories')
        carbs = request.POST.get('carbs')
        protein = request.POST.get('protein')
        fats = request.POST.get('fats')
        meal_date = request.POST.get('date', date.today())
        
        Meal.objects.create(
            user=request.user,
            meal_name=meal_name,
            meal_type=meal_type,
            calories=calories,
            carbs=carbs,
            protein=protein,
            fats=fats,
            date=meal_date
        )
        messages.success(request, 'Meal logged successfully!')
        return redirect('diet')
    
    meals = Meal.objects.filter(user=request.user)[:20]
    today = date.today()
    today_meals = Meal.objects.filter(user=request.user, date=today)
    total_calories = today_meals.aggregate(Sum('calories'))['calories__sum'] or 0
    total_carbs = today_meals.aggregate(Sum('carbs'))['carbs__sum'] or 0
    total_protein = today_meals.aggregate(Sum('protein'))['protein__sum'] or 0
    total_fats = today_meals.aggregate(Sum('fats'))['fats__sum'] or 0
    
    profile = UserProfile.objects.get(user=request.user)
    
    context = {
        'meals': meals,
        'total_calories': total_calories,
        'total_carbs': total_carbs,
        'total_protein': total_protein,
        'total_fats': total_fats,
        'today': today,
        'calorie_goal': profile.daily_calorie_goal,
        'calorie_progress': min(int((total_calories / profile.daily_calorie_goal) * 100), 100) if profile.daily_calorie_goal > 0 else 0,
    }
    
    return render(request, 'tracker/diet.html', context)

@login_required
def steps_view(request):
    if request.method == 'POST':
        steps = request.POST.get('steps')
        step_date = request.POST.get('date', date.today())
        
        StepCount.objects.update_or_create(
            user=request.user,
            date=step_date,
            defaults={'steps': steps}
        )
        messages.success(request, 'Steps updated successfully!')
        return redirect('steps')
    
    today = date.today()
    step_count_today = StepCount.objects.filter(user=request.user, date=today).first()
    steps_today = step_count_today.steps if step_count_today else 0
    
    profile = UserProfile.objects.get(user=request.user)
    step_progress = min(int((steps_today / profile.daily_step_goal) * 100), 100) if profile.daily_step_goal > 0 else 0
    
    recent_steps = StepCount.objects.filter(user=request.user)[:7]
    
    context = {
        'steps_today': steps_today,
        'step_goal': profile.daily_step_goal,
        'step_progress': step_progress,
        'recent_steps': recent_steps,
        'today': today,
    }
    
    return render(request, 'tracker/steps.html', context)

@login_required
def water_view(request):
    if request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'add':
            WaterIntake.objects.create(user=request.user, glasses=1, date=date.today())
            messages.success(request, 'Water intake logged!')
        
        return redirect('water')
    
    today = date.today()
    water_today = WaterIntake.objects.filter(user=request.user, date=today)
    total_water = water_today.aggregate(Sum('glasses'))['glasses__sum'] or 0
    
    profile = UserProfile.objects.get(user=request.user)
    water_progress = min(int((total_water / profile.daily_water_goal) * 100), 100) if profile.daily_water_goal > 0 else 0
    
    recent_water = water_today.order_by('-time')[:10]
    
    context = {
        'total_water': total_water,
        'water_goal': profile.daily_water_goal,
        'water_progress': water_progress,
        'recent_water': recent_water,
        'today': today,
    }
    
    return render(request, 'tracker/water.html', context)

@login_required
def history_view(request):
    period = request.GET.get('period', 'week')
    
    today = date.today()
    if period == 'week':
        start_date = today - timedelta(days=6)
        days_range = [start_date + timedelta(days=i) for i in range(7)]
    else:
        start_date = today - timedelta(days=29)
        days_range = [start_date + timedelta(days=i) for i in range(30)]
    
    workout_data = []
    calorie_data = []
    step_data = []
    water_data = []
    labels = []
    
    for day in days_range:
        labels.append(day.strftime('%m/%d'))
        
        daily_workouts = Workout.objects.filter(user=request.user, date=day).aggregate(Sum('calories_burned'))['calories_burned__sum'] or 0
        workout_data.append(daily_workouts)
        
        daily_meals = Meal.objects.filter(user=request.user, date=day).aggregate(Sum('calories'))['calories__sum'] or 0
        calorie_data.append(daily_meals)
        
        daily_steps = StepCount.objects.filter(user=request.user, date=day).first()
        step_data.append(daily_steps.steps if daily_steps else 0)
        
        daily_water = WaterIntake.objects.filter(user=request.user, date=day).aggregate(Sum('glasses'))['glasses__sum'] or 0
        water_data.append(daily_water)
    
    context = {
        'period': period,
        'labels': json.dumps(labels),
        'workout_data': json.dumps(workout_data),
        'calorie_data': json.dumps(calorie_data),
        'step_data': json.dumps(step_data),
        'water_data': json.dumps(water_data),
    }
    
    return render(request, 'tracker/history.html', context)

@login_required
def settings_view(request):
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        profile.daily_step_goal = int(request.POST.get('step_goal', 10000))
        profile.daily_calorie_goal = int(request.POST.get('calorie_goal', 2000))
        profile.daily_water_goal = int(request.POST.get('water_goal', 8))
        dark_mode = request.POST.get('dark_mode') == 'on'
        profile.dark_mode = dark_mode
        profile.save()
        
        messages.success(request, 'Settings updated successfully!')
        return redirect('settings')
    
    context = {
        'profile': profile,
    }
    
    return render(request, 'tracker/settings.html', context)

@login_required
def delete_workout(request, pk):
    workout = get_object_or_404(Workout, pk=pk, user=request.user)
    workout.delete()
    messages.success(request, 'Workout deleted successfully!')
    return redirect('workouts')

@login_required
def delete_meal(request, pk):
    meal = get_object_or_404(Meal, pk=pk, user=request.user)
    meal.delete()
    messages.success(request, 'Meal deleted successfully!')
    return redirect('diet')
