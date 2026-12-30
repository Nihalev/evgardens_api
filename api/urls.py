from django.urls import path
from .views import PlantView
from .auth_views import AuthStatusView
from .admin_views import AuditLogView
from .care_views import CareStatsView, HealthEntryView

urlpatterns = [
    path('item/', PlantView.as_view()),
    path('item/<int:id>/', PlantView.as_view()),
    path('auth/me/', AuthStatusView.as_view()),
    path('admin/audit-logs/', AuditLogView.as_view()),
    path('admin/stats/', CareStatsView.as_view()),
    path('plant/<int:plant_id>/health/', HealthEntryView.as_view()),
]
