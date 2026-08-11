from django.contrib import admin
from .models import Company, Client, Interaction

@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ('name', 'website', 'created_at')
    search_fields = ('name',)

@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'company', 'assigned_to', 'created_at')
    list_filter = ('company', 'assigned_to')
    search_fields = ('name', 'email', 'company__name')

@admin.register(Interaction)
class InteractionAdmin(admin.ModelAdmin):
    list_display = ('client', 'interaction_type', 'user', 'date')
    list_filter = ('interaction_type', 'date', 'user')
    search_fields = ('client__name', 'notes')