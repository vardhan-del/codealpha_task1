from django.contrib import admin
from .models import Report

@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ("title", "student_name", "topic", "created_at")
    search_fields = ("title", "student_name", "roll_number", "topic")
    list_filter = ("topic", "created_at")
