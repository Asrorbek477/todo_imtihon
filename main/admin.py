from django.contrib import admin
from .models import Student, Reja

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('ism', 'yosh', 'kurs')
    search_fields = ('ism',)
    list_filter = ('kurs',)
    list_display_links = ('ism',)

@admin.register(Reja)
class RejaAdmin(admin.ModelAdmin):
    list_display = ('sarlavha', 'student', 'bajarildi', 'sana')
    search_fields = ('sarlavha',)
    list_filter = ('bajarildi', 'sana')
    list_display_links = ('sarlavha',)
    autocomplete_fields = ['student']