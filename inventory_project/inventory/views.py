from django.shortcuts import render, redirect, get_object_or_404
from .models import InventoryItem
from .forms import InventoryItemForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from .models import InventoryItem
from django.shortcuts import render



@login_required
def item_list(request):
    query = request.GET.get('q')
    item_list = InventoryItem.objects.filter(user=request.user)

    if query:
        item_list = item_list.filter(
            Q(name__icontains=query) |
            Q(inventory_number__icontains=query) |
            Q(category__icontains=query) |
            Q(location__icontains=query) |
            Q(responsible_person__icontains=query)
        )

    paginator = Paginator(item_list, 10)  # Показывать по 10 записей на странице
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'inventory/item_list.html', {'page_obj': page_obj, 'query': query})

@login_required
def item_list(request):
    items = InventoryItem.objects.filter(user=request.user)  # Фильтрация по пользователю
    return render(request, 'inventory/item_list.html', {'items': items})


@login_required
def item_create(request):
    if request.method == 'POST':
        form = InventoryItemForm(request.POST)
        if form.is_valid():
            item = form.save(commit=False)
            item.user = request.user  # Присваиваем текущего пользователя
            item.save()
            messages.success(request, "Имущество успешно добавлено.")
            return redirect('item_list')
    else:
        form = InventoryItemForm()
    return render(request, 'inventory/item_form.html', {'form': form, 'title': 'Добавить имущество'})


@login_required
def item_edit(request, pk):
    item = get_object_or_404(InventoryItem, pk=pk, user=request.user)  # Защита от чужих записей
    if request.method == 'POST':
        form = InventoryItemForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            messages.success(request, "Имущество успешно обновлено.")
            return redirect('item_list')
    else:
        form = InventoryItemForm(instance=item)
    return render(request, 'inventory/item_form.html', {'form': form, 'title': 'Редактировать имущество'})


@login_required
def item_delete(request, pk):
    item = get_object_or_404(InventoryItem, pk=pk, user=request.user)  # Защита от чужих записей
    if request.method == 'POST':
        item.delete()
        messages.success(request, "Имущество успешно удалено.")
        return redirect('item_list')
    return render(request, 'inventory/item_confirm_delete.html', {'item': item})


def home_redirect(request):
    if request.user.is_authenticated:
        return redirect('item_list')
    return redirect('login')
