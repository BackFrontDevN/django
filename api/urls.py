from django.urls import path
from .views import (
    BranchListAPIView, BranchRetrieveAPIView,
    ProcessListAPIView, ProcessRetrieveAPIView,
    DealListAPIView, DealRetrieveAPIView,
)

app_name = 'api'

urlpatterns = [
    path('branches/', BranchListAPIView.as_view(), name='branch-list'),
    path('branches/<int:pk>/', BranchRetrieveAPIView.as_view(), name='branch-detail'),
    path('processes/', ProcessListAPIView.as_view(), name='process-list'),
    path('processes/<int:pk>/', ProcessRetrieveAPIView.as_view(), name='process-detail'),
    path('deals/', DealListAPIView.as_view(), name='deal-list'),
    path('deals/<int:pk>/', DealRetrieveAPIView.as_view(), name='deal-detail'),
]
