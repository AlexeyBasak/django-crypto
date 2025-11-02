from django.contrib import admin
from .models import Cryptosystem, Operation


@admin.register(Cryptosystem)
class CryptosystemAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'id')
    list_display_links = ('name',)
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ('slug',)
    ordering = ('name',)

    def get_readonly_fields(self, request, obj=None):
        if obj:
            return self.readonly_fields
        return ()


@admin.register(Operation)
class OperationAdmin(admin.ModelAdmin):
    list_display = ('cryptosystem', 'executed_at', 'short_input', 'short_output')
    list_filter = ('cryptosystem', 'executed_at')
    search_fields = ('input_data', 'output_data')
    readonly_fields = ('executed_at',)
    date_hierarchy = 'executed_at'
    ordering = ('-executed_at',)

    @admin.display(description='Вход (кратко)')
    def short_input(self, obj):
        if len(obj.input_data) > 50:
            return obj.input_data[:50] + '…'
        return obj.input_data

    @admin.display(description='Выход (кратко)')
    def short_output(self, obj):
        if len(obj.output_data) > 50:
            return obj.output_data[:50] + '…'
        return obj.output_data