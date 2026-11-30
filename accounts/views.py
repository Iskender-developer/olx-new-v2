from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .forms import UserCreationForm, ProfileForm
from .models import SellerProfile


def register(request):
    form = UserCreationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        SellerProfile.objects.create(user=user)
        login(request, user)
        return redirect('home')
    return render(request, '', {'form': form})

@login_required
def edit_profile(request):
    profile = request.user.seller

    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=profile)

        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ProfileForm(instance=profile)
    return render(request, '', {'form': form})

