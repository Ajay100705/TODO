from django.shortcuts import render, redirect, get_object_or_404
from .models import Tasks

def home(request):
    if request.method == "POST":
        task_text = request.POST.get("task")

        if task_text:
            Tasks.objects.create(
                user =request.user,
                task = task_text)
            return redirect('tasks:home')
        
    tasks = Tasks.objects.filter(user = request.user).order_by("-created_at")

    
    return render(request, 'home.html', {"tasks" : tasks})

def delete_task(request, task_id):
    task = get_object_or_404(Tasks, id = task_id, user = request.user)
    task.delete()
    return redirect('tasks:home')

def toggle_task(request, task_id):
    task = get_object_or_404(Tasks, id=task_id, user = request.user)
    task.completed = not task.completed
    task.save()
    return redirect('tasks:home')