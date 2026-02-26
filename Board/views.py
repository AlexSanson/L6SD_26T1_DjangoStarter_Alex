from django.shortcuts import get_object_or_404, redirect, render

from .models import Description, Title


def index(request):
    return render(request, "Board/index.html")

def about(request):
    return render(request, "Board/about.html")

def board(request):
    if request.method == "POST":
        description_id = request.POST.get("description_id")
        if description_id:
            selected_description = get_object_or_404(Description, pk=description_id)
            selected_description.votes += 1
            selected_description.save(update_fields=["votes"])
        return redirect("board")

    titles = Title.objects.prefetch_related("description_set").order_by("-pub_date")
    return render(request, "Board/board.html", {"titles": titles})
# Create your views here.
