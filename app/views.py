from django.shortcuts import render, get_object_or_404
from .models import Client, Order

def client_list(request):
    clients = Client.objects.all()
    return render(request, 'client_list.html', {
        'clients': clients,
    })

def client_detail(request, client_id):
    client = get_object_or_404(Client, id=client_id)
    orders = client.order_set.all()

    start_date = request.GET.get('start_date', '')
    end_date = request.GET.get('end_date', '')

    if start_date:
        orders = orders.filter(date__gte=start_date)
    if end_date:
        orders = orders.filter(date__lte=end_date)

    return render(request, 'client_detail.html', {
        'client': client,
        'orders': orders,
        'start_date': start_date,
        'end_date': end_date,
    })