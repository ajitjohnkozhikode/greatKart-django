from django.contrib import admin
from .models import Account
from django.contrib.auth.admin import UserAdmin
class AccountAdmin(UserAdmin):
    list_display = ('email', 'username', 'date_joined', 'last_login', 'is_admin', 'is_staff', 'first_name', 'last_name')
    search_fields = ('email', 'username')
    readonly_fields = ('date_joined', 'last_login')
    list_display_links = ('email', 'first_name', 'last_name')
    ordering=('-date_joined',)

    filter_horizontal = ()
    list_filter = ()
    fieldsets = ()
# Register your models here.
admin.site.register(Account, AccountAdmin)
