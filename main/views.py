from django.shortcuts import render


# Create your views here.

def index(request):
    # context = {
    #     "votings":
    # }

    return render(request, "index.html")