from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm

from .models import WasteEntry
from .forms import WasteEntryForm

# ------------------ Authentication ------------------

def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if not username or not password:
            messages.error(request, "Please fill out all fields.")
            return redirect("register")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect("register")

        User.objects.create_user(username=username, password=password)
        messages.success(request, "Registration successful! Please log in.")
        return redirect("login")

    return render(request, "register.html")


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("waste_list")
        else:
            messages.error(request, "Invalid username or password.")
            return redirect("login")
    return render(request, "login.html")


def logout_view(request):
    logout(request)
    return redirect("login")

# ------------------ CRUD Views ------------------

@login_required(login_url="login")
def waste_list(request):
    entries = WasteEntry.objects.filter(user=request.user).order_by("-recorded_at")
    return render(request, "waste_list.html", {"entries": entries})


@login_required(login_url="login")
def waste_create(request):
    if request.method == "POST":
        form = WasteEntryForm(request.POST)
        if form.is_valid():
            waste_entry = form.save(commit=False)
            waste_entry.user = request.user
            waste_entry.save()
            messages.success(request, "Entry added successfully!")
            return redirect("waste_list")
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = WasteEntryForm()
    return render(request, "waste_form.html", {"form": form, "title": "Add Entry"})


@login_required(login_url="login")
def waste_update(request, pk):
    entry = get_object_or_404(WasteEntry, pk=pk, user=request.user)
    if request.method == "POST":
        form = WasteEntryForm(request.POST, instance=entry)
        if form.is_valid():
            form.save()
            messages.success(request, "Entry updated successfully!")
            return redirect("waste_list")
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = WasteEntryForm(instance=entry)
    return render(request, "waste_form.html", {"form": form, "title": "Edit Entry"})


@login_required(login_url="login")
def waste_delete(request, pk):
    entry = get_object_or_404(WasteEntry, pk=pk, user=request.user)
    if request.method == "POST":
        entry.delete()
        messages.success(request, "Entry deleted successfully!")
        return redirect("waste_list")
    return render(request, "waste_confirm_delete.html", {"entry": entry})

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created successfully! You can now log in.')
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})