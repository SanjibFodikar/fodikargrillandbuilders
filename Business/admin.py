from django.contrib import admin

# Register your models here.
from Business.models import product,PriceCategory,GalleryItem,contactOption,BuilderMaterialRate

class productAdmin(admin.ModelAdmin):
    list_display=('service_image','service_title')
admin.site.register(product, productAdmin)


# gallery admin create
class GalleryItemAdmin(admin.ModelAdmin):
    list_display=('title','image','category','price_category','description','created_at')
    list_filter=('category',)
    search_fields=('title',)
admin.site.register(GalleryItem,GalleryItemAdmin)

# price admin create
class PriceCategoryAdmin(admin.ModelAdmin):
    list_display=('name','price')
admin.site.register(PriceCategory,PriceCategoryAdmin)


class contactOptionAdmin(admin.ModelAdmin):
    list_display=('contactIcon','contactHeading','contactTitle','contactResponse')
admin.site.register(contactOption,contactOptionAdmin)

# building material rate section start

class BuilderMaterialRateAdmin(admin.ModelAdmin):
    list_display=('category','name','type_or_size','unit','rate')
admin.site.register(BuilderMaterialRate,BuilderMaterialRateAdmin)
    
# building material rate section end