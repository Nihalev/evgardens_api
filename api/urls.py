from django.urls import path
from .views import PlantView
from .auth_views import AuthStatusView
from .admin_views import AuditLogView
from .care_views import CareStatsView, HealthEntryView
from .sharing_views import PlantIdentificationView, PublicPlantView, SharePlantView
from .team_views import TeamInviteVerifyView, TeamInviteView
from .integration_views import ClimateView, DiseasePestView, WebhookView
from .store_views import CheckoutVerifyView, CheckoutView, CheckoutWebhookView, ContactView, OrderAdminView

urlpatterns = [
    path('item/', PlantView.as_view()),
    path('item/<int:id>/', PlantView.as_view()),
    path('auth/me/', AuthStatusView.as_view()),
    path('admin/audit-logs/', AuditLogView.as_view()),
    path('admin/stats/', CareStatsView.as_view()),
    path('plant/<int:plant_id>/health/', HealthEntryView.as_view()),
    path('share/<int:id>/', SharePlantView.as_view()),
    path('public/<str:token>/', PublicPlantView.as_view()),
    path('identify/', PlantIdentificationView.as_view()),
    path('team/invite/', TeamInviteView.as_view()),
    path('team/invite/verify/', TeamInviteVerifyView.as_view()),
    path('climate/', ClimateView.as_view()),
    path('plant/<int:plant_id>/issues/', DiseasePestView.as_view()),
    path('webhooks/', WebhookView.as_view()),
    path('contact/', ContactView.as_view()),
    path('checkout/', CheckoutView.as_view()),
    path('checkout/verify/', CheckoutVerifyView.as_view()),
    path('checkout/webhook/', CheckoutWebhookView.as_view()),
    path('admin/orders/', OrderAdminView.as_view()),
]
