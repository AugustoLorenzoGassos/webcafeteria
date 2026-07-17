from django.contrib import admin
from .models import Menu, Food, Order

class MenuAdmin(admin.ModelAdmin):
    readonly_fields = ('created', 'updated',)
    list_display = ('title','description',)
    search_fields = ('title','description')

class FoodAdmin(admin.ModelAdmin):
    readonly_fields=('created','updated',)
    list_display=('name','description','cost','menu_name',)
    search_fields=('name','menu_name')
    list_filter=('name','cost','menu__title')

    def menu_name(self, obj):
        return obj.menu.title
    
    menu_name.short_description = "Menus"

class OrderAdmin(admin.ModelAdmin):
    readonly_fields = ('date', )
    ordering = ('name', )
    search_fields = ('name', 'email', )
    list_display = ('name', 'total', 'date', )

admin.site.register(Menu, MenuAdmin)
admin.site.register(Food, FoodAdmin)
admin.site.register(Order, OrderAdmin)
