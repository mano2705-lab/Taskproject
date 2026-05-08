from django.shortcuts import render, redirect
from . models import Task
from collections import defaultdict
from django.utils import timezone
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
from django.contrib.auth import logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth import authenticate, login

# Create your views here.

@login_required
def task_list(request):
    tasks = Task.objects.filter(user=request.user)
    # pending_tasks = tasks.filter(completed_tasks = False)
    # completed_tasks = tasks.filter(completed_tasks = True)
    if request.method == "POST":
        title = request.POST.get("title")
        if title:
            Task.objects.create(title=title, user=request.user)
        return redirect("task_list")
    
    grouped_task = defaultdict(list)
    for task in tasks:
        date = task.created_at.date()
        
        today = timezone.now().date()
        yesterday = today - timezone.timedelta(days=1)
        
        if date == today:
            key = "Today"
        elif date == yesterday:
            key = "Yesterday"
        else:
            key = date.strftime("%d %b %y")
            
        grouped_task[key].append(task)
            
    return render(request, 'tasks/task_list.html', {'grouped_tasks': dict(grouped_task)})

@login_required
def delete_task(request, id):
    task = Task.objects.filter(id=id, user=request.user).first()
    if not task:
        return redirect('task_list')
    task.delete()
    return redirect('task_list')

@login_required
def toggle_task(request, id):
    task = Task.objects.filter(id=id, user=request.user).first()
    if not task:
        return redirect('task_list')
    # print("b",task.completed)
    task.completed = not task.completed
    task.save()
    # print("a",task.completed)
    return redirect('task_list')

@login_required
def edit_task(request, id):
    task = Task.objects.filter(id=id, user=request.user).first()

    if not task:
        return redirect('task_list')

    if request.method == "POST":
        title = request.POST.get("title")
        if title:
            task.title = title
            task.save()
            return redirect('task_list')

    return render(request, 'tasks/edit_task.html', {'task': task})

def logout_view(request):
    logout(request)
    return redirect('login')

def signup(request):
    form = UserCreationForm()

    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('task_list')

    return render(request, 'tasks/signup.html', {'form': form})

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('task_list')

    return render(request, 'tasks/login.html')