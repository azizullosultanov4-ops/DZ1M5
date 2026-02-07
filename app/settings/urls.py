from django.urls import path
from app.settings.views import HelloAPIView

urlpatterns = [
    path('', HelloAPIView.as_view(), name='hello'),
]
