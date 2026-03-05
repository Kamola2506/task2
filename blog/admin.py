from django.contrib import admin
from .models import Feedback


admin.site.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'question', 'created_at', 'updated_at', 'answered_by')

# Register your models here.
