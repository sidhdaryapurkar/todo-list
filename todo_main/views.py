from django.http import HttpResponse
from django.shortcuts import render

from todo.models import Task

def home(request):
    # return HttpResponse("<h1>This is home page</h1>")
    # return render(request, 'home.html')

    tasks = Task.objects.filter(is_completed = False).order_by("-updated_at")

    completed_tasks = Task.objects.filter(is_completed = True)
    context = {
        "tasks" : tasks,
        "completed_tasks": completed_tasks,
    }

    return render(request, 'home.html', context)