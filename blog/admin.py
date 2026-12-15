from django.contrib import admin

from .models import GuestbookEntry


@admin.register(GuestbookEntry)
class GuestbookEntryAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'is_checked')
    list_filter = ('is_checked',)
    list_editable = ('is_checked',)
    search_fields = ('full_name', 'email', 'text')
