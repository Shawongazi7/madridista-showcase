from django.urls import path

from . import views


urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('trophies/', views.trophies, name='trophies'),
    path('players/', views.players, name='players'),
    path('gallery/', views.gallery, name='gallery'),
    path('contact/', views.contact_page, name='contact'),
    path('register/', views.register_page, name='register'),
    path('login/', views.login_page, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.logout_page, name='logout'),
    path('index.html', views.index, name='index_html'),
    path('about.html', views.about, name='about_html'),
    path('trophies.html', views.trophies, name='trophies_html'),
    path('players.html', views.players, name='players_html'),
    path('gallery.html', views.gallery, name='gallery_html'),
    path('contact.html', views.contact_page, name='contact_html'),
    path('register.html', views.register_page, name='register_html'),
    path('login.html', views.login_page, name='login_html'),
    path('dashboard.html', views.dashboard, name='dashboard_html'),
]
