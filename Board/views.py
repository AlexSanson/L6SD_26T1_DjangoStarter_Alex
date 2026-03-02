from django.contrib.auth import login as auth_login
from django.contrib.auth import logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.shortcuts import get_object_or_404, redirect, render

from .models import Description, Post


def index(request):
    return render(request, "Board/index.html")

def about(request):
    return render(request, "Board/about.html")

@login_required(login_url="login")
def board(request):
    if request.method == "POST":
        title_text = request.POST.get("title_text", "").strip()
        description_text = request.POST.get("description_text", "").strip()

        if title_text and description_text:
            post = Post.objects.create(title=title_text)
            Description.objects.create(post=post, description_text=description_text)
            return redirect("board")

        description_id = request.POST.get("description_id")
        if description_id:
            selected_description = get_object_or_404(Description, pk=description_id)
            selected_description.likes += 1
            selected_description.save(update_fields=["likes"])
        return redirect("board")

    posts = Post.objects.prefetch_related("description_set").order_by("-pub_date")
    return render(request, "Board/board.html", {"posts": posts})

def login(request):
    if request.user.is_authenticated:
        return redirect("board")

    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            auth_login(request, form.get_user())
            return redirect("board")
    else:
        form = AuthenticationForm()

    return render(request, "Board/login.html", {"form": form})

def signup(request):
    if request.user.is_authenticated:
        return redirect("board")

    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            return redirect("board")
    else:
        form = UserCreationForm()

    return render(request, "Board/signup.html", {"form": form})


def logout(request):
    auth_logout(request)
    return redirect("index")
