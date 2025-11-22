from django.shortcuts import render

def index(request):
    return render(request, 'index.html')


def PatternForGames(request):
    return render(request, 'pattern_game.html')
# Create your views here.
def GamePlaceholder(request):
    return render(request, 'gamePage.html')