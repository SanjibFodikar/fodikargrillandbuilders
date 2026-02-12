from django.shortcuts import render
from Business.models import product,PriceCategory,GalleryItem,contactOption,ContactForm,BuilderMaterialRate
from Business.forms import UserForm
from django.core.mail import send_mail
from django.contrib import messages
# Create your views here.


# my home page view start ....................

def home(request):
    productData=product.objects.all()
    items=GalleryItem.objects.all()
    return render(request, "business/index.html",{
        'productData':productData,
        'items':items
    })

def base(request):

    return render(request, "business/base.html")

def Contact(request):
    d=""
    contactOptiondata = contactOption.objects.all()
    form = UserForm()

    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            data = form.save()

            emailtext = f"""
Hi {data.username},

I am Shyamal Fadikar, proprietor of Fadikar Grill & Builders.
We manufacture all types of grills and also supply construction materials such as sand, stone chips, cement, and TMT bars.
For quality grill work and reliable material supply, please feel free to contact us.
We look forward to working with you.

আমি শ্যামল ফাদিকার, ফাদিকার গ্রিল অ্যান্ড বিল্ডার্স-এর স্বত্বাধিকারী।
আমরা সকল প্রকার গ্রিল তৈরি করি এবং পাশাপাশি বালি, স্টোন চিপস, সিমেন্ট ও TMT বারসহ বিভিন্ন নির্মাণ সামগ্রী সরবরাহ করে থাকি।
উন্নত মানের গ্রিলের কাজ ও নির্ভরযোগ্য ম্যাটেরিয়াল সাপ্লাইয়ের জন্য আমাদের সঙ্গে যোগাযোগ করতে পারেন।
আপনাদের সঙ্গে কাজ করার অপেক্ষায় রইলাম।
"""
            send_mail(
                subject="Wish From Sanjib",
                message=emailtext,
                from_email="sanjibdjango2005@gmail.com",
                recipient_list=[data.email],
                fail_silently=False,
            )
            
            d=f"Thank you {data.username}! Your message has been submitted successfully."
            form = UserForm()  # reset form after submit

    return render(request, 'business/contact.html', {
        'contactOptiondata': contactOptiondata,
        'form': form,
        'd':d
    })


# order page start

def Order(request):
    prices = PriceCategory.objects.all()
    material=BuilderMaterialRate.objects.all()
    return render(request,'business/order.html',{
        'prices':prices,
        'material':material,
    })