from django.contrib import admin
from .models import Usuario, Veiculo, Movimento

admin.site.register(Usuario)
admin.site.register(Veiculo)
admin.site.register(Movimento)