from django.contrib import admin
from .models import Service
from .models import Membership
from .models import Schedule
from .models import Trainer


@admin.register(Trainer)
class TrainerAdmin(admin.ModelAdmin):
    list_display = ['name', 'specialization', 'experience', 'is_available']
    prepopulated_fields = {"slug": ("name",)}

@admin.register(Membership)
class MembershipAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'duration_months')
    search_fields = ('name',)

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    search_fields = ('name', 'description')
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'description', 'icon','price')
        }),
    )

@admin.register(Schedule)
class ScheduleAdmin(admin.ModelAdmin):
    list_display = ('day', 'time', 'trainer', 'activity')
    search_fields = ('day', 'time', 'trainer', 'activity')
    fieldsets = (
        ('Basic Information', {
            'fields': ('day', 'time', 'trainer', 'activity')
        }),
    )
    
    