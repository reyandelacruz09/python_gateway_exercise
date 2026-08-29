from django.contrib import admin

# Register your models here.

from . models import Donation, Transaction

admin.site.register(Donation)
admin.site.register(Transaction)



