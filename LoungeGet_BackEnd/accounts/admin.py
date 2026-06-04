from django.contrib import admin
from .models import User, Profile, Role, PasswordResetToken # type: ignore
# Register your models here.

class AccountsAdmin(admin.ModelAdmin): # type: ignore
  pass


admin.site.register(User, AccountsAdmin)
admin.site.register(Profile, AccountsAdmin)
admin.site.register(Role, AccountsAdmin)
admin.site.register(PasswordResetToken, AccountsAdmin)
