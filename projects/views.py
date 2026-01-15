from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.decorators import login_required
from .models import Project
from .forms import ProjectForm

# Create your views here.

@login_required
def project_list(request):
    projects = Project.objects.filter(members=request.user)
    return render(request, "projects/project_list.html", {"projects" : projects} )

def project_create(request):
    form = ProjectForm(request.POST)
    if request.method == "POST":
        if form.is_valid():
            project = form.save(commit=False)
            project.owner = request.user
            project.save()
            project.members.add(request.user)
            form.save_m2m()
            return redirect("project_list")
        else:
            form=ProjectForm(request.POST)
    return render(request, "projects/project_form.html", {"form" : form, "title" : "Create Project"})
        

def project_edit(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if project.owner != request.user:
        return redirect('project_list')
    if request.method == "POST":
        form = ProjectForm(request.POST, instance=project)
        if form.is_valid():
            form.save()
            return redirect('project_list')
    else:
        form=ProjectForm(instance=project)
    return render(request, "projects/project_form.html", { "form" : form, "title" : "Edit Project"})


def project_delete(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if project.owner != request.user:
        return redirect('project_list')
    if request.method == "POST":
        project.delete()
        return redirect('project_list')
    return render(request, "projects/project_delete.html", {"project" : project})

@login_required
def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk)

    if request.user not in project.members.all():
        return redirect('project_list')

    tasks = project.tasks.all()

    return render(request, 'projects/project_detail.html', {
        'project': project,
        'tasks': tasks
    })
