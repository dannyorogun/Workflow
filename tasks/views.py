from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Task
from .forms import TaskForm
from projects.models import Project

# Create your views here.

@login_required
def task_list(request, project_id):
    project = get_object_or_404(Project, id = project_id)
    if request.user not in project.members.all():
        return redirect("project_list")
    tasks = project.tasks.all()
    return render(request, "tasks/tasks_list.html", {"tasks" : tasks, "project" : project} )


@login_required
def task_create(request, project_id):
    project = get_object_or_404(Project, id=project_id)
    if request.user not in project.members.all():
        return redirect("project_list")
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.project = project
            task.save()
            return redirect("project_detail", pk=project.id)
    else:
        form = TaskForm()
    return render(request, "tasks/task_create.html", {"project" : project, "form" : form, "title": "Create Task"})
    

@login_required
def task_edit(request, project_id, task_id):
    project = get_object_or_404(Project, id=project_id)
    task = get_object_or_404(Task, id=task_id, project=project)
    if request.user != project.owner:
        return redirect('task_list', project_id=project.id)

    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task_list', project_id=project.id)
    else:
        form = TaskForm(instance=task)
    return render(request, 'tasks/task_create.html', {'form': form, 'project': project, 'title': 'Edit Task'})

@login_required
def task_delete(request, project_id, task_id):
    project = get_object_or_404(Project, id=project_id)
    task = get_object_or_404(Task, id=task_id, project=project)
    if request.user != project.owner:
        return redirect('task_list', project_id=project.id)

    if request.method == 'POST':
        task.delete()
        return redirect('task_list', project_id=project.id)
    return render(request, 'tasks/task_confirm_delete.html', {'task': task, 'project': project})

@login_required
def task_toggle(request, pk):
    task = get_object_or_404(Task, pk=pk)
    project = task.project

    if request.user not in project.members.all():
        return redirect("project_list")

    if request.method == "POST":
        task.completed = not task.completed
        task.save()
    
    print("USER:", request.user)
    print("MEMBERS:", project.members.all())

    return redirect("project_detail", pk=project.id)

@login_required
def my_tasks(request):
    tasks = Task.objects.filter(assigned_to = request.user).order_by("completed")
    return render(
        request,
        "tasks/mytasks.html",
        {"tasks": tasks}
    )


