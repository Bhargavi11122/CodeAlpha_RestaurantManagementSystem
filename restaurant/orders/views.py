from django.shortcuts import render, redirect
from .models import MenuItem, Order


def menu_view(request):
    items = MenuItem.objects.all()
    return render(request, 'menu.html', {'items': items})


def place_order(request):
    if request.method == 'POST':
        table = request.POST.get('table_no')
        selected_item_ids = request.POST.getlist('items')
        if not selected_item_ids:
            return redirect('menu_view')
        new_order = Order.objects.create(table_number=table)
        total = 0
        for item_id in selected_item_ids:
            food_item = MenuItem.objects.get(id=item_id)
            new_order.items.add(food_item)
            total += food_item.price
        new_order.total_price = total
        new_order.save()
        return render(request, 'success.html', {'order': new_order})
    return redirect('menu_view')
