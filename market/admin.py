from django.contrib import admin
from django.utils.safestring import mark_safe
from .models import Category, Product, Order, OrderItem

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}      

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'unit', 'is_available')
    list_editable = ('price', 'is_available')
    list_filter = ('category', 'is_available')
    search_fields = ('name',)


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0 
    
   
    fields = ('product', 'price', 'quantity', 'get_total')
    
    
    
    readonly_fields = ('product', 'price', 'quantity', 'get_total')

    def get_total(self, obj):
        if obj.price and obj.quantity:
            return f"{(obj.price * obj.quantity):,} so'm"
        return "0 so'm"
    get_total.short_description = "Jami summa"

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    # Ro'yxatda manzil ustunini ham chiqaramiz
    list_display = ('id', 'customer_name', 'phone', 'delivery_type', 'address_link', 'total_amount', 'is_processed', 'created_at')
    list_editable = ('is_processed',)
    list_filter = ('is_processed', 'delivery_type', 'created_at')
    search_fields = ('customer_name', 'phone', 'address')
    

    inlines = [OrderItemInline]


    def address_link(self, obj):
        if obj.address and "Geolokatsiya:" in obj.address:
            # Havolani ajratib olamiz
            url = obj.address.replace("Geolokatsiya: ", "").strip()
            return mark_safe(f'<a href="{url}" target="_blank" style="background-color: #2E7D32; color: white; padding: 5px 10px; border-radius: 4px; text-decoration: none;"><i class="fa fa-map-marker"></i> Xaritada ochish</a>')
        return obj.address or "Manzil kiritilmagan"
    
    address_link.short_description = "Manzil / Geolokatsiya"