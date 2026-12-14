from django.contrib import admin
from .models import DailyReport

@admin.register(DailyReport)
class DailyReportAdmin(admin.ModelAdmin):
    list_display = ('report_date', 'total_sales', 'total_transactions', 'total_items_sold')
    list_filter = ('report_date',)