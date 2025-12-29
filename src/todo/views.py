from django.shortcuts import render,redirect
from .models import TodoDB
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required
def list_tasks(request):
    list_tasks = TodoDB.objects.filter(user = request.user)
    return render(request,'todo/index.html',{'tasks':list_tasks})

@login_required
def add_task(request):
    if request.method == 'POST':
        task = request.POST.get('task')
        if task:
            TodoDB.objects.create(title=task, user = request.user)
    return redirect('list_tasks')

@login_required
def delete_task(request, task_id):
    print(task_id)
    task = TodoDB.objects.get(id = task_id,user=request.user)
    task.delete()
    return redirect('list_tasks')

@login_required
def complete_task(request, task_id):
    task = TodoDB.objects.get(id = task_id,user=request.user)
    print("this is task ",task)
    print("this is task.complete ",task.complete)
    task.complete = not task.complete
    task.save()
    return redirect('list_tasks')
