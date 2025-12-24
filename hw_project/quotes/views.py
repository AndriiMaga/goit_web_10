from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from .models import Quote, Author
from django.contrib.auth.decorators import login_required
from .forms import AuthorForm, QuoteForm

# Create your views here.


def main(request, page=1):
    quotes = Quote.objects.all()
    paginator = Paginator(quotes, 10)
    quotes_on_page = paginator.page(page)
    return render(request, "quotes/index.html", {"quotes": quotes_on_page})


def author(request, author_id):
    author = get_object_or_404(Author, id=author_id)
    quotes = Quote.objects.filter(author=author)
    return render(request,"quotes/author.html",{"author": author, "quotes": quotes})

@login_required
def add_author(request):
    if request.method == "POST":
        form = AuthorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("quotes:root")
    else:
        form = AuthorForm()

    return render(request, "quotes/add_author.html", {"form": form})

@login_required
def add_quote(request):
    if request.method == "POST":
        form = QuoteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("quotes:root")
    else:
        form = QuoteForm()

    return render(request, "quotes/add_quote.html", {"form": form})