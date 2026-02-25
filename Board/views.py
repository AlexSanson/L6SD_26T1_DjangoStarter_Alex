from django.shortcuts import render


def index(request):
    return render(request, "Board/index.html")

def about(request):
    return render(request, "Board/about.html")

def board(request):
    return render(request, "Board/board.html")
# Create your views here.
