from django.contrib import admin
from .models import Post,User
# Register your models here.

class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'bio')

class UserAdmin(admin.ModelAdmin):
    list_display = ('name', 'surname', 'age', 'username')

admin.site.register(Post,PostAdmin)
admin.site.register(User,UserAdmin)        