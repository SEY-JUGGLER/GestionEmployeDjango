from django.contrib import admin

# Register your models here.

#importation des models 
from .models import *

#donne a l'admin le pouvoir de faire un CRUD sur Employe
admin.site.register(Employe)