from django.contrib import admin

# Register your models here.

from file_csv.models import *

admin.site.register(Bank)

admin.site.register(Branch)