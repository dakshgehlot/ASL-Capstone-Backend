from django.urls import path
from .views import predict_word

urlpatterns = [
    path('predict/', predict_word, name='predict_word'),
]