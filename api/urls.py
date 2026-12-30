from django.urls import path
from .views import PlantView
from .auth_views import AuthStatusView
from .admin_views import AuditLogView

urlpatterns = [
    path('item/', PlantView.as_view()),
    path('item/<int:id>/', PlantView.as_view()),
    path('auth/me/', AuthStatusView.as_view()),
    path('admin/audit-logs/', AuditLogView.as_view()),
]
