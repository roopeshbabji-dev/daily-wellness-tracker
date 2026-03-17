from django.shortcuts import render
from wellness.models import DailyWellness
from django.contrib.auth.decorators import login_required
from django.db.models import Avg, Sum

@login_required
def analytics_view(request):

    # User data
    data = DailyWellness.objects.filter(user=request.user)

    # ===== AVERAGES =====
    avg_sleep = data.aggregate(Avg('sleep_hours'))['sleep_hours__avg'] or 0
    total_steps = data.aggregate(Sum('steps'))['steps__sum'] or 0
    avg_water = data.aggregate(Avg('water_intake'))['water_intake__avg'] or 0
    avg_calories = data.aggregate(Avg('calories'))['calories__avg'] or 0

    # ===== LAST 7 DAYS =====
    last7 = data.order_by('-date')[:7]
    last7 = last7[::-1]   # reverse for correct order

    dates = [str(i.date) for i in last7]
    steps = [i.steps for i in last7]
    sleep = [float(i.sleep_hours) for i in last7]

    # For bootstrap progress bars
    steps_data = list(zip(dates, steps))
    sleep_data = list(zip(dates, sleep))

    # TABLE RECORDS (THIS WAS MISSING ❌)
    records = data.order_by('-date')

    context = {
        'avg_sleep': round(avg_sleep, 2),
        'total_steps': total_steps,
        'avg_water': round(avg_water, 2),
        'avg_calories': round(avg_calories, 2),

        'dates': dates,
        'steps': steps,
        'sleep': sleep,

        'steps_data': steps_data,
        'sleep_data': sleep_data,
        'records': records,   # now defined ✅
    }

    return render(request, 'analytics.html', context)
