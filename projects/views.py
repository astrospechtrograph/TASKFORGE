from django.shortcuts import render, get_object_or_404, redirect
from .models import Task, Project
from .forms import TaskForm, ProjectForm
from django.contrib.auth.decorators import login_required


@login_required
def projects_view(request):
    projects = Project.objects.filter(owner=request.user)
    return render(request, 'projects/projects.html', {'projects': projects})


@login_required
def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk, owner=request.user)
    tasks = project.tasks.all()
    
    task_stats = {
        'total': tasks.count(),
        'todo': tasks.filter(status='todo').count(),
        'in_progress': tasks.filter(status='in_progress').count(),
        'done': tasks.filter(status='done').count(),
    }
    
    context = {
        'project': project,
        'tasks': tasks,
        'task_stats': task_stats,
        'user': request.user
    }

    return render(request, 'projects/projectdetail.html', context)


@login_required
def create_task(request, pk):
    project = get_object_or_404(Project, pk=pk, owner=request.user)

    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False) # вопрос
            task.project = project
            task.save()
            return redirect('project-detail', pk=project.pk)
    else:
        form = TaskForm()
    
    form = TaskForm()

    print(form)

    context = {
        'form': form,
        'project': project,
    }

    return render(request, 'projects/createtask.html', context)


@login_required
def create_project(request):
    if request.method == "POST":
        form = ProjectForm(request.POST)
        if form.is_valid():
            project = form.save(commit=False)
            project.owner = request.user
            project.save()
            return redirect('projects')
    else:
        form = ProjectForm()

    context = {
        'form': form,
    }
    return render(request, 'projects/createproject.html', context)