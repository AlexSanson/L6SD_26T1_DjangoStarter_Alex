from django.shortcuts import get_object_or_404, redirect, render

from .models import Description, Post


def index(request):
    return render(request, "Board/index.html")

def about(request):
    return render(request, "Board/about.html")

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
    return render(request, "Board/login.html")

def signup(request):
    return render(request, "Board/signup.html")
