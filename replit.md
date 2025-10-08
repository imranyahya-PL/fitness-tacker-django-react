# FitTrack - Fitness Tracking Web Application

## Overview
FitTrack is a modern, fully-functional fitness tracking web application built with Django and featuring a beautiful, responsive UI. The application helps users track their daily workouts, diet, steps, and water intake with interactive visualizations and progress tracking.

**Created:** October 8, 2025
**Status:** Fully functional MVP

## Tech Stack
- **Backend:** Python 3.11, Django 5.2.7
- **Database:** SQLite
- **Frontend:** HTML5, Tailwind CSS (via CDN), JavaScript
- **Charts:** Chart.js
- **Icons:** Font Awesome

## Features Implemented

### Core Features
1. **User Authentication**
   - Signup and login system using Django's built-in authentication
   - User-specific data isolation
   - Session management

2. **Workout Tracker**
   - Log exercises with name, duration, calories burned, and notes
   - View daily total calories burned
   - Delete workouts
   - Track workout history

3. **Diet Tracker**
   - Log meals with calories and macros (carbs, protein, fats)
   - Support for different meal types (breakfast, lunch, dinner, snack)
   - View daily calorie and macro totals
   - Progress tracking against daily calorie goal
   - Delete meals

4. **Step Counter**
   - Manual step input
   - Circular progress indicator showing goal completion
   - Quick increment buttons (+1000, +2500, +5000)
   - Recent activity history

5. **Water Intake Tracker**
   - Quick-add water logging (one click per glass)
   - Circular progress visualization
   - Today's log with timestamps
   - Hydration reminders and tips

6. **Dashboard**
   - Daily summary cards for calories burned/consumed, steps, and water
   - Weekly workout calories chart (Chart.js)
   - Progress bars for all goals
   - Quick action buttons

7. **History & Reports**
   - Weekly and monthly view toggle
   - Four separate charts:
     - Workout calories burned (line chart)
     - Calorie intake (line chart)
     - Daily steps (bar chart)
     - Water intake (line chart)

8. **Settings**
   - Customize daily goals (steps, calories, water)
   - Dark mode toggle with persistence
   - Account information display

### UI/UX Features
- Gradient backgrounds (purple theme)
- Smooth animations and transitions
- Card-based layouts with hover effects
- Responsive design (mobile-friendly)
- Font Awesome icons throughout
- Dark mode support
- Progress bars and circular indicators
- Color-coded data visualization

## Project Structure
```
.
├── fitness_tracker/          # Django project settings
│   ├── settings.py          # Main configuration
│   ├── urls.py              # Root URL configuration
│   └── wsgi.py
├── tracker/                  # Main app
│   ├── models.py            # Database models
│   ├── views.py             # View logic
│   ├── urls.py              # App URLs
│   └── admin.py             # Admin configuration
├── templates/                # HTML templates
│   ├── base.html            # Base template with navigation
│   └── tracker/             # App-specific templates
│       ├── login.html
│       ├── signup.html
│       ├── dashboard.html
│       ├── workouts.html
│       ├── diet.html
│       ├── steps.html
│       ├── water.html
│       ├── history.html
│       └── settings.html
├── static/                   # Static files (CSS, JS, images)
├── db.sqlite3               # SQLite database
└── manage.py                # Django management script
```

## Database Models

### UserProfile
- Extends Django User model
- Fields: daily_step_goal, daily_calorie_goal, daily_water_goal, dark_mode
- Default goals: 10,000 steps, 2,000 calories, 8 glasses of water

### Workout
- Fields: user, exercise_name, duration, calories_burned, notes, date
- Tracks individual workout sessions

### Meal
- Fields: user, meal_name, meal_type, calories, carbs, protein, fats, date
- Meal types: breakfast, lunch, dinner, snack

### StepCount
- Fields: user, steps, date
- One entry per user per day (unique together constraint)

### WaterIntake
- Fields: user, glasses, date, time
- Multiple entries per day allowed

## Getting Started

### First Time Setup
1. The server is already running on port 5000
2. Visit the login page
3. Click "Sign up here" to create an account
4. Set your fitness goals in Settings
5. Start tracking your fitness journey!

### Usage Tips
- Use the dashboard for a quick overview of your daily progress
- Log workouts and meals as you complete them
- Update your steps throughout the day
- Log water intake regularly to stay hydrated
- Check the History page to see your trends
- Adjust goals in Settings as you progress

## Development Notes

### Current Configuration
- DEBUG mode is enabled
- ALLOWED_HOSTS set to '*' for development
- Static files served via Django's development server
- Tailwind CSS loaded via CDN (for development)

### Known Warnings
- Tailwind CDN warning in browser console (expected for development)
- Some LSP type hints warnings (cosmetic, not affecting functionality)

## Recent Changes
- **Oct 8, 2025:** Initial project creation with all core features implemented
- All templates created with gradient backgrounds and animations
- Chart.js integration for data visualization
- Dark mode support with user preference persistence
- Responsive design for mobile and desktop

## Future Enhancements (Not Implemented)
- Email/push notifications for water and workout reminders
- Advanced weekly/monthly trend analysis
- Data export to PDF/CSV
- Exercise library with preset exercises
- Social features for sharing progress
- Mobile app version
