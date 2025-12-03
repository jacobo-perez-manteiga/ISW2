from django.urls import path

from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('about', views.about, name='about'),
    path('destinations/', views.destinations, name='destinations'),
    path('destination/<int:pk>', views.DestinationDetailView.as_view(), name='destination_detail'),
    path('destination/<int:destination_id>/review/', views.ReviewCreateDestination.as_view(), name='review_destination'),
    path('cruise/<int:pk>', views.CruiseDetailView.as_view(), name='cruise_detail'),
    path('cruise/<int:cruise_id>/review/', views.ReviewCreateCruise.as_view(), name='review_cruise'),
    path('info_request', views.InfoRequestCreate.as_view(), name='info_request'),
]