from django.contrib import admin
from .models import Post, ContactMessage
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User
from .models import Categories
from .models import UserDetails
from .models import Profile

    
class UserAdmin(BaseUserAdmin):
    model = User
    list_display = ('username', 'email', 'is_staff', 'is_active')
    list_filter = ('is_staff', 'is_active')
    fieldsets = (
        (None, {'fields': ('username', 'email', 'password')}),
        ('Permissions', {'fields': ('is_staff', 'is_active', 'groups', 'user_permissions')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'password1', 'password2', 'is_staff', 'is_active')}
        ),
    )
    search_fields = ('username', 'email')
    ordering = ('username',)




admin.site.register(User, UserAdmin)
admin.site.register(Post)
admin.site.register(ContactMessage)
admin.site.register(Categories)
admin.site.register(UserDetails)
admin.site.register(Profile)
