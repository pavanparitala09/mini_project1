from django.contrib import admin
from .models import UserRegistrationModel, HeartDataModel

@admin.register(UserRegistrationModel)
class UserRegistrationAdmin(admin.ModelAdmin):
    list_display = ['name', 'loginid', 'email', 'mobile', 'status', 'created_at']
    list_filter = ['status', 'city', 'state']
    search_fields = ['name', 'loginid', 'email']

@admin.register(HeartDataModel)
class HeartDataAdmin(admin.ModelAdmin):
    list_display = ['age', 'sex', 'cp', 'target']
    list_filter = ['sex', 'cp', 'target']
    search_fields = ['age']


