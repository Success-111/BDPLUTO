from django.contrib import admin
from contact.models import ContactMessage

# Register your models here.
@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'message', 'created_at')
    search_fields = ('name', 'email', 'message')
    readonly_fields = ('created_at',)
