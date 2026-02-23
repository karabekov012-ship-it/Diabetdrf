from django.urls import path
from .views import DiabetPredict

urlpatterns = [
    path('predict/', DiabetPredict.as_view(), name='diabet_predict')
]