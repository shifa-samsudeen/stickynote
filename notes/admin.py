from django.contrib import admin
from .models import Note

@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')  # Show these columns in admin
    search_fields = ('title', 'content')    # Add search in admin
    ordering = ('-created_at',) 