
from django.shortcuts import render, get_object_or_404, redirect
from .models import Project
from .forms import ProjectForm

def project_list(request):
    projects = Project.objects.order_by('-created_at')
    return render(request, 'todos/project_list.html', {'projects': projects})

def project_create(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('todos:list')
    else:
        form = ProjectForm()
    return render(request, 'todos/project_form.html', {'form': form, 'title': 'Add Project'})

def project_update(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if request.method == 'POST':
        form = ProjectForm(request.POST, instance=project)
        if form.is_valid():
            form.save()
            return redirect('todos:list')
    else:
        form = ProjectForm(instance=project)
    return render(request, 'todos/project_form.html', {'form': form, 'title': 'Edit Project'})

def project_delete(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if request.method == 'POST':
        project.delete()
        return redirect('todos:list')
    return render(request, 'todos/project_confirm_delete.html', {'project': project})

def project_toggle(request, pk):
    project = get_object_or_404(Project, pk=pk)
    project.is_done = not project.is_done
    project.save()
    return redirect('todos:list')
