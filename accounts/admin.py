
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser
from .models import InternshipRequest

admin.site.register(InternshipRequest)

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Student Information', {
            'fields': ('student_id', 'faculty'),
        }),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Student Information', {
            'fields': ('student_id', 'faculty'),
        }),
    )

    list_display = (
        'username',
        'email',
        'student_id',
        'faculty',
        'is_staff',
    )
