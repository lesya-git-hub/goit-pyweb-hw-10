
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Count

from .forms import AuthorForm, QuoteForm
from .models import Quote, Author, Tag


def author_detail(request, author_id):
    author = get_object_or_404(Author, pk=author_id)

    return render(
        request,
        'quotes/author_detail.html',
        context={'author': author}
    )

def main(request):
    quotes = Quote.objects.all()
    paginator = Paginator(quotes, 10)

    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    top_tags = Tag.objects.annotate(
        num_quotes=Count('quotes')
    ).order_by('-num_quotes')[:10]

    return render(
        request,
        'quotes/index.html',
        context={
            'page_obj': page_obj,
            'top_tags': top_tags,
        }
    )

@login_required
def add_author(request):
    if request.method == 'POST':
        form = AuthorForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect(to='main')
    else:
        form = AuthorForm()

    return render(request, 'quotes/add_author.html', {'form': form})


@login_required
def add_quote(request):
    if request.method == 'POST':
        form = QuoteForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect(to='main')
    else:
        form = QuoteForm()

    return render(request, 'quotes/add_quote.html', {'form': form})

def quotes_by_tag(request, tag_name):
    tag = get_object_or_404(Tag, name=tag_name)
    quotes = Quote.objects.filter(tags=tag)

    paginator = Paginator(quotes, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    top_tags = Tag.objects.annotate(
        num_quotes=Count('quotes')
    ).order_by('-num_quotes')[:10]

    return render(
        request,
        'quotes/index.html',
        context={
            'page_obj': page_obj,
            'top_tags': top_tags,
            'selected_tag': tag,
        }
    )