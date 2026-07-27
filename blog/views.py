from django.shortcuts import render, get_object_or_404
from .models import Category, Article

def home(request):
    categories = Category.objects.all()
    featured_articles = Article.objects.filter(is_featured=True)[:5]
    latest_articles = Article.objects.all()[:6]
    
    context = {
        'categories': categories,
        'featured_articles': featured_articles,
        'latest_articles': latest_articles,
    }
    return render(request, 'blog/index.html', context)


def news_list(request):
    articles = Article.objects.all().order_by('-created_at')
    
    return render(request, 'blog/news_list.html', {'articles': articles})


def article_detail(request, slug):
    categories = Category.objects.all()
    article = get_object_or_404(Article, slug=slug)

    context = {
        'categories': categories,
        'article': article,
    }
    return render(request, 'blog/article_detail.html', context)


def about(request):
    categories = Category.objects.all()
    return render(request, 'blog/about.html', {'categories': categories})

def contact(request):
    categories = Category.objects.all()
    return render(request, 'blog/contact.html', {'categories': categories})
