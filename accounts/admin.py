from django.contrib import admin
from .models import Register

class RegisterAdmin(admin.ModelAdmin):
    list_display = ('id','username','email','password',)


admin.site.register(Register, RegisterAdmin)