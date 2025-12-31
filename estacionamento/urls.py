from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', views.login, name='login'),
    path('valida_login/', views.valida_login, name='valida_login'),
    path('cadastro/', views.cadastro_usuario, name='cadastro_usuario'),
    path('sair/', views.sair, name='sair'),
    path('', views.home, name='home'),
    path('home/', views.home, name='home_redirect'),
    path('novo-veiculo/', views.cadastrar_veiculo, name='cadastrar_veiculo'),
    path('nova-entrada/', views.cadastrar_entrada, name='cadastrar_entrada'),
    path('fechar-saida/<int:id>/', views.fechar_saida, name='fechar_saida'),
    path('historico/', views.historico, name='historico'),
    path('deletar-movimento/<int:id>/', views.deletar_movimento, name='deletar_movimento'),
]