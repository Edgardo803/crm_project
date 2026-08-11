import csv  # <-- Agrega esta línea al principio del archivo
from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from .models import Client, Interaction
from .forms import ClientForm
from django.db.models import Count
from .models import Client, Interaction, Company

def client_list(request):
    query = request.GET.get('q', '')
    if query:
        clients = Client.objects.filter(
            Q(name__icontains=query) |
            Q(email__icontains=query) |
            Q(company__name__icontains=query)
        )
    else:
        clients = Client.objects.all()
    
    return render(request, 'crm/client_list.html', {'clients': clients, 'query': query})

def client_detail(request, pk):
    client = get_object_or_404(Client, pk=pk)
    return render(request, 'crm/client_detail.html', {'client': client})

def client_create(request):
    if request.method == 'POST':
        form = ClientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('client_list')
    else:
        form = ClientForm()
    return render(request, 'crm/client_form.html', {'form': form})

def client_update(request, pk):
    client = get_object_or_404(Client, pk=pk)
    if request.method == 'POST':
        form = ClientForm(request.POST, instance=client)
        if form.is_valid():
            form.save()
            return redirect('client_detail', pk=client.pk)
    else:
        form = ClientForm(instance=client)
    return render(request, 'crm/client_form.html', {'form': form})

def client_delete(request, pk):
    client = get_object_or_404(Client, pk=pk)
    client.delete()
    return redirect('client_list')

def add_interaction(request, pk):
    client = get_object_or_404(Client, pk=pk)
    if request.method == 'POST':
        interaction_type = request.POST.get('interaction_type')
        notes = request.POST.get('notes')
        
        Interaction.objects.create(
            client=client,
            user=request.user if request.user.is_authenticated else None,
            interaction_type=interaction_type,
            notes=notes
        )
    return redirect('client_detail', pk=client.pk)

    import csv
from django.http import HttpResponse
from .models import Client

def export_clients_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="clientes.csv"'

    # Para que Excel en español lo abra bien con tildes, agregamos BOM
    response.write(u'\ufeff'.encode('utf8'))

    writer = csv.writer(response, delimiter=';')
    writer.writerow(['Nombre', 'Email', 'Teléfono', 'Empresa', 'Comercial Asignado'])

    clients = Client.objects.all().select_related('company', 'assigned_to')
    for client in clients:
        company_name = client.company.name if client.company else 'Sin Empresa'
        assigned_to_name = client.assigned_to.username if client.assigned_to else 'Sin Asignar'
        writer.writerow([client.name, client.email, client.phone, company_name, assigned_to_name])

    return response

def dashboard_stats(request):
    total_clients = Client.objects.count()
    total_companies = Company.objects.count()
    total_interactions = Interaction.objects.count()
    
    # Clientes por comercial
    clients_per_user = Client.objects.values('assigned_to__username').annotate(total=Count('id'))

    context = {
        'total_clients': total_clients,
        'total_companies': total_companies,
        'total_interactions': total_interactions,
        'clients_per_user': clients_per_user,
    }
    return render(request, 'crm/dashboard.html', context)

def export_clients_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="clientes.csv"'

    # Para asegurar compatibilidad de tildes y caracteres en Excel
    response.write(u'\ufeff'.encode('utf8'))

    writer = csv.writer(response, delimiter=';')
    writer.writerow(['Nombre', 'Email', 'Teléfono', 'Empresa', 'Comercial Asignado'])

    clients = Client.objects.all().select_related('company', 'assigned_to')
    for client in clients:
        company_name = client.company.name if client.company else 'Sin Empresa'
        assigned_to_name = client.assigned_to.username if client.assigned_to else 'Sin Asignar'
        writer.writerow([client.name, client.email, client.phone, company_name, assigned_to_name])

    return response