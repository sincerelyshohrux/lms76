from django.contrib import admin

# Register your models here.
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'role', 'is_staff')
    list_filter = ('role', 'is_staff')

    fieldsets = UserAdmin.fieldsets + (
        ("Rol ma'lumoti", {'fields': ('role',)}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Rol ma'lumoti", {'fields': ('role',)}),
    )