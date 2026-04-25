from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User
from django import forms

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()
        return user

def signup_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            # Redirect to index page after successful signup
            return redirect('index')
    else:
        form = CustomUserCreationForm()
    return render(request, 'dashboard/signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('index')
    else:
        form = AuthenticationForm()
    return render(request, 'dashboard/login.html', {'form': form})

@login_required
def index(request):
    return render(request, 'dashboard/index.html')

# Your other views should also have @login_required decorator
@login_required
def supply_chain(request):
    return render(request, 'dashboard/supplychain.html')
@login_required
def index(request):
    return render(request, 'dashboard/index.html')
@login_required
def sales(request):
    return render(request, 'dashboard/sales.html')
@login_required
def supplychain(request):
    return render(request, 'dashboard/supplychain.html')
@login_required
def inventry(request):
    return render(request, 'dashboard/inventry.html')
@login_required
def profile(request):
    return render(request, 'dashboard/profile.html')
@login_required
def settings(request):
    return render(request, 'dashboard/settings.html')