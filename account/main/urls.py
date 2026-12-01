from django.urls import path

from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('settings/', views.settings, name='settings'),
    path('statistics/', views.statistics, name='statistics'),
    path('history/', views.history, name='history'),
    path('rules/', views.rules, name='rules'),

    path('save-name/', views.save_name, name='save_name'),
    path('delete-name/', views.delete_name, name='delete_name'),
    path('save-theme/', views.save_theme, name='save_theme'),
    path('save-language/', views.save_language, name='save_language'),
]