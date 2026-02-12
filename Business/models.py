from django.db import models
from tinymce.models import HTMLField
from django.core.validators import RegexValidator
# Create your models here.
class product(models.Model):
    service_image = models.URLField(max_length=500, blank=True, null=True)
    service_title=models.CharField(max_length=50)


# gallery section start

from PIL import Image

class PriceCategory(models.Model):
    name = models.CharField(max_length=100)   # Window Grill, Gate, etc
    price = models.CharField(max_length=100) # ₹250 per sq ft

    def __str__(self):
        return f"{self.name} - {self.price}"


class GalleryItem(models.Model):

    CATEGORY_CHOICES = [
        ('window', 'Window Grill'),
        ('gate', 'Gate'),
        ('balcony', 'Balcony'),
        ('stair', 'Stair Railing'),
        ('temple', 'Temple Steel Work'),
        ('custom', 'Custom Design'),
    ]

    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='gallery/')
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)

    price_category = models.ForeignKey(
        PriceCategory,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    description = HTMLField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
# contact option start

class contactOption(models.Model):
    contactIcon=models.CharField(max_length=50)
    contactHeading=models.CharField(max_length=100)
    contactTitle=models.CharField(max_length=100)
    contactResponse=models.CharField(max_length=100)


class ContactForm(models.Model):
    username = models.CharField(max_length=150)
    email = models.EmailField()
    # phone_number = models.CharField(max_length=15)
    phone_number = models.CharField(
        max_length=10,
        validators=[
            RegexValidator(
                regex=r'^\d{10}$',
                message='Phone number must be exactly 10 digits'
            )
        ]
    )

    message = HTMLField()

    def __str__(self):
        return self.username
    

class BuilderMaterialRate(models.Model):
    CATEGORY_CHOICES = [
        ('cement', 'Cement'),
        ('sand', 'Sand'),
        ('brick', 'Brick'),
        ('chips', 'Stone Chips'),
        ('chemical', 'Construction Chemical'),
        ('tmt', 'TMT Bar'),
    ]

    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    name = models.CharField(max_length=100)   # Company / Item Name
    type_or_size = models.CharField(
        max_length=100,
        blank=True,   # form এ ফাঁকা রাখা যাবে
        null=True     # database এ NULL হবে
    )
    unit = models.CharField(max_length=50)
    rate = models.DecimalField(
        max_digits=10,      # মোট কত digit (₹99999999.99)
        decimal_places=2    # দশমিকের পরে কত ঘর
    )

