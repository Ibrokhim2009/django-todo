from django.http import HttpResponseRedirect
from django.shortcuts import redirect, render
from django.urls import reverse
from app.forms import TodoForm
from .models import Todo

def index(request):
    edit_id = request.GET.get('edit_id')
    todo = Todo.objects.all().order_by('-date')
    form = TodoForm()

    if request.method == 'POST':
        edit_id = request.POST.get('edit_id')
        if edit_id:
            task = Todo.objects.get(id=edit_id)
            form = TodoForm(request.POST, instance=task)
        else:
            form = TodoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    elif edit_id:
        task = Todo.objects.get(id=edit_id)
        form = TodoForm(instance=task)

    return render(request, 'todo.html', {
        'todo': todo,
        'form': form,
        'edit_id': edit_id
    })


def delete(request, id):
    task = Todo.objects.get(id=id)
    task.delete()
    return redirect('home')