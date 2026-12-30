from django.urls import path
from .views import PlantView
from .auth_views import AuthStatusView

urlpatterns = [
    path('item/', PlantView.as_view()),
    path('item/<int:id>/', PlantView.as_view()),
    path('auth/me/', AuthStatusView.as_view()),
]
