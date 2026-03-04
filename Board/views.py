from django.contrib.auth import login as auth_login
from django.contrib.auth import logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CustomUserCreationForm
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
            is_ajax = request.headers.get("x-requested-with") == "XMLHttpRequest"

            if selected_description.liked_by.filter(pk=request.user.pk).exists():
                selected_description.liked_by.remove(request.user)
                selected_description.likes = max(0, selected_description.likes - 1)
                selected_description.save(update_fields=["likes"])

                if is_ajax:
                    return JsonResponse(
                        {
                            "liked": False,
                            "already_liked": False,
                            "likes": selected_description.likes,
                        }
                    )
                return redirect("board")

            selected_description.liked_by.add(request.user)
            selected_description.likes += 1
            selected_description.save(update_fields=["likes"])

            if is_ajax:
                return JsonResponse(
                    {
                        "liked": True,
                        "already_liked": False,
                        "likes": selected_description.likes,
                    }
                )

        return redirect("board")

    posts = Post.objects.prefetch_related("description_set", "description_set__liked_by").order_by("-pub_date")
    liked_description_ids = set(
        Description.objects.filter(liked_by=request.user).values_list("id", flat=True)
    )
    return render(
        request,
        "Board/board.html",
        {"posts": posts, "liked_description_ids": liked_description_ids},
    )


@login_required(login_url="login")
def description_detail(request, description_id):
    description = get_object_or_404(Description.objects.select_related("post"), pk=description_id)
    return render(
        request,
        "Board/description_detail.html",
        {"description": description, "post": description.post},
    )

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
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            return redirect("board")
    else:
        form = CustomUserCreationForm()

    return render(request, "Board/signup.html", {"form": form})


def logout(request):
    auth_logout(request)
    return redirect("index")
