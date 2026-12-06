
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import CustomUser, InternshipRequest


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):

    fieldsets = UserAdmin.fieldsets + (
        ('Additional Information', {
            'fields': ('student_id', 'faculty')
        }),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Additional Information', {
            'fields': ('student_id', 'faculty')
        }),
    )


@admin.register(InternshipRequest)
class InternshipRequestAdmin(admin.ModelAdmin):

    list_display = (
        'student',
        'company_name',
        'position',
        'status'
    )

    list_filter = ('status',)

    search_fields = (
        'student__username',
        'company_name',
        'position'
    )
