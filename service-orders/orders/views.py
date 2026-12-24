from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from .models import ServiceOrder
from .forms import OrderForm
@login_required
def order_list(request):
    orders = ServiceOrder.objects.order_by("completed","-created")
    if request.GET.get("status") == "open": orders = orders.filter(completed=False)
    return render(request,"orders/list.html",{"orders":orders})
@login_required
def create_order(request):
    form = OrderForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("orders")
    return render(request,"orders/form.html",{"form":form})
@login_required
@require_POST
def complete_order(request,pk):
    order = get_object_or_404(ServiceOrder,pk=pk)
    order.completed=True
    order.save(update_fields=["completed"])
    return redirect("orders")
