from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import IncidentTrackingViewSet, IncidentIssuserViewSet, IssuserDeviceViewSet


incident_tracking_router = DefaultRouter()
incident_tracking_router.register("", IncidentTrackingViewSet)

incident_issuser_router = DefaultRouter()
incident_issuser_router.register("", IncidentIssuserViewSet)

# i didn't want to install another dependency like drf-nested-routers for this simple API.
# we are using the regex experssions to be able to have the id of the issuser, if we make <int:issuser_pk> will not work
# we make it nested beacuse the device couldn't be created without an issuser
incident_issuser_router.register(
    r"(?P<issuser_pk>[^/.]+)/devices", IssuserDeviceViewSet, basename="issuser-devices"
)


urlpatterns = [
    path("incident-tracking/", include(incident_tracking_router.urls)),
    path("incident-issuser/", include(incident_issuser_router.urls)),
]
