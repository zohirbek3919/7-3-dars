from django.shortcuts import render, redirect
from django.http import HttpRequest
from .forms import NewForm, CategoryForm, ComentForm
from .models import Category, New


def home(request):
    categories = Category.objects.all()
    news = New.objects.all()
    context = {
        'categories': categories,
        'news': news,
    }
    return render(request, 'main/index.html', context)


def new_detail(request, new_id):
    new = New.objects.get(id=new_id)
    categories = Category.objects.all()
    context = {
        'new': new,
        'categories': categories,
        'form': ComentForm()
    }
    return render(request, 'main/detail.html', context)


def new_by_categories(request, category_id):
    categories = Category.objects.all()
    category = Category.objects.get(id=category_id)
    news = New.objects.filter(turi=category)

    context = {
        'categories': categories,
        'news': news,
        'type': category.name,
    }
    return render(request, 'main/index.html', context)


def add_new(request: HttpRequest):
    if request.user.is_authenticated:
        if request.method == 'POST':
            form = NewForm(data=request.POST, files=request.FILES)
            if form.is_valid():
                new = form.save()
                return redirect('detail', new_id=new.pk)
        else:
            form = NewForm()
        categories = Category.objects.all()
        context = {
            'form': form,
            'categories': categories,
        }
        return render(request, 'main/add_new.html', context)
    else:
        return redirect('home')

def update_new(request, new_id):
    new = New.objects.get(pk=new_id)

    if request.method == 'POST':
        form = NewForm(data=request.POST, files=request.FILES, instance=new)
        if form.is_valid():
            form.save()
            return redirect('detail', new_id=new.id)

    form = NewForm(instance=new)
    categories = Category.objects.all()
    context = {
        'form': form,
        'categories': categories,
    }
    return render(request, 'main/add_new.html', context)


def delete_new(request, new_id:int):
    new = New.objects.get(id=new_id)
    if request.method == 'POST':
        new.delete()
        return redirect('home')

    categories = Category.objects.all()
    context = {
        'new': new,
        'categories': categories,
    }
    return render(request, 'main/confirm_delete.html', context)


def update_category(request, category_id):
    category = Category.objects.get(pk=category_id)

    if request.method == 'POST':
        form = CategoryForm(data=request.POST, instance=category)
        if form.is_valid():
            form.save()
            return redirect('home')

    form = CategoryForm(instance=category)
    categories = Category.objects.all()
    context = {
        'form': form,
        'categories': categories,
    }
    return render(request, 'main/add_new.html', context)


def delete_category(request, category_id):
    category = Category.objects.get(id=category_id)
    if request.method == 'POST':
        category.delete()
        return redirect('home')

    categories = Category.objects.all()
    context = {
        'category': category,
        'categories': categories,
    }
    return render(request, 'main/confirm_delete.html', context)