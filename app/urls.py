from django.urls import path
from app.views import HelloAPIVIew

urlpatterns = [
    path("", HelloAPIVIew.as_view(), name='hello')
]