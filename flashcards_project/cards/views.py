from django.shortcuts import render, redirect, get_object_or_404
from .models import Flashcard
from .forms import FlashcardForm
from django.core.serializers import serialize
from django.core.paginator import Paginator

def home(request):
    cards = Flashcard.objects.all()
    return render(request, 'cards/home.html', {'cards': cards})

def add_card(request):
    form = FlashcardForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('home')
    return render(request, 'cards/add_card.html', {'form': form})

def edit_card(request, pk):
    card = get_object_or_404(Flashcard, pk=pk)
    form = FlashcardForm(request.POST or None, instance=card)
    if form.is_valid():
        form.save()
        return redirect('home')
    return render(request, 'cards/edit_card.html', {'form': form})

def delete_card(request, pk):
    card = get_object_or_404(Flashcard, pk=pk)
    if request.method == "POST":
        card.delete()
    return redirect('home')

def quiz_start(request):
    """Redirect to first question or home if no cards"""
    cards = Flashcard.objects.all()
    if not cards.exists():
        return redirect('home')
    return redirect('quiz_question', page=1)

def quiz_question(request, page):
    cards = Flashcard.objects.all()
    if not cards.exists():
        return redirect('home')
    
    paginator = Paginator(cards, 1)  # 1 card per page
    total_pages = paginator.num_pages
    
    if page < 1 or page > total_pages:
        return redirect('home')
    
    card_page = paginator.get_page(page)
    card = card_page.object_list[0]
    
    context = {
        'card': card,
        'current_page': page,
        'total_pages': total_pages,
        'has_next': page < total_pages,
        'has_prev': page > 1,
    }
    return render(request, 'cards/quiz_simple.html', context)