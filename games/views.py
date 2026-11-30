from django.shortcuts import render, get_object_or_404
from .models import BoardGame

def game_list(request):
    games = BoardGame.objects.all()
    return render(request, "games/index.html", {"games": games})

def game_detail(request, slug):
    game = get_object_or_404(BoardGame, slug=slug)
    return render(request, "games/detail.html", {"game": game})