from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = RegisterForm()
    return render(request, 'pro/register.html', {'form': form})


@login_required
def home(request):
    user_groups = request.user.groups.values_list('name', flat=True)
    is_manager = 'Managers' in user_groups
    return render(request, 'pro/home.html', {
        'user': request.user,
        'user_groups': user_groups,
        'is_manager': is_manager,
    })