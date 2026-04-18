from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('submit/', views.submit_report, name='submit'),
    path('track/<str:tracking_id>/', views.track_status, name='track'),
    path('confirm/<str:tracking_id>/', views.confirm_fix, name='confirm'),
    path('final/<str:tracking_id>/', views.final_confirmation, name='final'),
]