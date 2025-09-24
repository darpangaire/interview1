from django.shortcuts import render,redirect,get_object_or_404
from .models import Task
# Create your views here.

def home(request):
  if request.method == 'POST':
    title = request.POST.get('title')
    description = request.POST['description']
    if title:
      Task.objects.create(title=title,description=description,is_completed = True)
      
    return redirect('home')
  
  
  
  
  
  tasks = Task.objects.all().order_by("-created_at")
  return render(request,'home.html',{'tasks':tasks})


def update_task(request,pk):
  task = get_object_or_404(Task,pk=pk)
  
  if request.method == 'POST':
    task.title = request.POST.get('title')
    task.description = request.POST.get('description')
    task.is_completed = request.POST.get('is_completed') =="on"
    task.save()
    
    return redirect('home')
  
  return render(request,'update.html',{'tasks':task})


def delete_task(request,pk):
  task = get_object_or_404(Task,pk=pk)
  task.delete()
  return redirect('home')


    
  