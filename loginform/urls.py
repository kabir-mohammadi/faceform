from django.urls import path
from . import views

urlpatterns = [
    path('', views.form, name='form'),
    path('save_info/<str:info>', views.save_info, name="save_info")
]
