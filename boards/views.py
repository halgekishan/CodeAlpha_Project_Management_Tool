from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Q
from .models import Project, Board, Task, TaskComment
from .forms import RegisterForm, ProjectForm, BoardForm, TaskForm, TaskCommentForm, AddMemberForm


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('project_list')
    else:
        form = RegisterForm()
    return render(request, 'boards/register.html', {'form': form})


@login_required
def project_list(request):
    projects = Project.objects.filter(Q(owner=request.user) | Q(members=request.user)).distinct()
    if request.method == 'POST':
        form = ProjectForm(request.POST)
        if form.is_valid():
            project = form.save(commit=False)
            project.owner = request.user
            project.save()
            for name in ['To Do', 'In Progress', 'Done']:
                Board.objects.create(project=project, name=name, order=['To Do', 'In Progress', 'Done'].index(name))
            return redirect('project_detail', pk=project.pk)
    else:
        form = ProjectForm()
    return render(request, 'boards/project_list.html', {'projects': projects, 'form': form})


@login_required
def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk)
    boards = project.boards.prefetch_related('tasks')
    board_form = BoardForm()
    member_form = AddMemberForm()
    return render(request, 'boards/project_detail.html', {
        'project': project, 'boards': boards, 'board_form': board_form, 'member_form': member_form
    })


@login_required
def add_board(request, project_pk):
    project = get_object_or_404(Project, pk=project_pk)
    if request.method == 'POST':
        form = BoardForm(request.POST)
        if form.is_valid():
            board = form.save(commit=False)
            board.project = project
            board.order = project.boards.count()
            board.save()
    return redirect('project_detail', pk=project_pk)


@login_required
def add_member(request, project_pk):
    project = get_object_or_404(Project, pk=project_pk)
    if request.method == 'POST':
        form = AddMemberForm(request.POST)
        if form.is_valid():
            try:
                u = User.objects.get(username=form.cleaned_data['username'])
                project.members.add(u)
                messages.success(request, f"{u.username} added to project.")
            except User.DoesNotExist:
                messages.error(request, "User not found.")
    return redirect('project_detail', pk=project_pk)


@login_required
def add_task(request, board_pk):
    board = get_object_or_404(Board, pk=board_pk)
    if request.method == 'POST':
        form = TaskForm(request.POST, project=board.project)
        if form.is_valid():
            task = form.save(commit=False)
            task.board = board
            task.order = board.tasks.count()
            task.save()
            form.save_m2m()
    return redirect('project_detail', pk=board.project_id)


@login_required
def move_task(request, task_pk):
    task = get_object_or_404(Task, pk=task_pk)
    if request.method == 'POST':
        new_board_id = request.POST.get('board_id')
        board = get_object_or_404(Board, pk=new_board_id, project=task.board.project)
        task.board = board
        task.order = board.tasks.count()
        task.save()
    return redirect('project_detail', pk=task.board.project_id)


@login_required
def task_detail(request, task_pk):
    task = get_object_or_404(Task, pk=task_pk)
    if request.method == 'POST':
        form = TaskCommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.task = task
            comment.author = request.user
            comment.save()
            return redirect('task_detail', task_pk=task.pk)
    else:
        form = TaskCommentForm()
    return render(request, 'boards/task_detail.html', {'task': task, 'form': form})
