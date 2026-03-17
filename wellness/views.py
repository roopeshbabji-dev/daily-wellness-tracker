from django.shortcuts import render ,redirect
from .models import DailyWellness
from django.contrib.auth.decorators import login_required
from django.db.models import Avg

# Create your views here.

@login_required
def dashboard(request):
    data = DailyWellness.objects.filter(user=request.user).order_by('-date')[:7]

    avg_steps = data.aggregate(Avg('steps'))['steps__avg']
    avg_water = data.aggregate(Avg('water_intake'))['water_intake__avg']
    avg_sleep = data.aggregate(Avg('sleep_hours'))['sleep_hours__avg']
    avg_calories = data.aggregate(Avg('calories'))['calories__avg']

    return render(request,'dashboard.html',{
        'data':data,
        'avg_steps':round(avg_steps or 0),
        'avg_water':round(avg_water or 0,1),
        'avg_sleep':round(avg_sleep or 0,1),
        'avg_calories':round(avg_calories or 0),
    })

@login_required
def add_wellness(request):
    if request.method == 'POST':
        DailyWellness.objects.create(
            user=request.user,
            water_intake=request.POST['water'],
            steps=request.POST['steps'],
            sleep_hours=request.POST['sleep'],
            calories=request.POST['calories'],
            weight=request.POST['weight'],
            height=request.POST['height'],
            mood=request.POST['mood'],
        )
        return redirect('dashboard')

    return render(request, 'add_wellness.html')


