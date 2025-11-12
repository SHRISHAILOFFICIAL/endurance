from django.contrib import admin
from .models import Shift, Volunteer

@admin.register(Shift)
class ShiftAdmin(admin.ModelAdmin):
    list_display = ('title', 'start_time', 'end_time', 'created_by')

@admin.register(Volunteer)
class VolunteerAdmin(admin.ModelAdmin):
    list_display = ('shift', 'user', 'status')
