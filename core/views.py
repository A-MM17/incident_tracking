from rest_framework.viewsets import ModelViewSet
from rest_framework.exceptions import NotFound

from .api_examples import (CREATE_INCIDENT_EXAMPLE, CREATE_INCIDENT_ISSUSER_EXAMPLE, PUT_INCIDENT_EXAMPLE)

from drf_spectacular.utils import extend_schema_view, extend_schema

from core.models import Incident, IncidentIssuser, IssuserDevice
from .serializers import (
    IncidentSerializer,
    IncidentIssuserSerializer,
    IssuserDeviceSerializer,
)


class BaseModelViewSet(ModelViewSet):
    """Base Model class for common attrs/methods"""

    http_method_names = [
        "get",
        "post",
        "put",
        "delete",
        "options",
    ]  # we don't allow patch as it could have side-effect
    #  page_size, ...
    # permissions, throtlling, authentication, ...

@extend_schema(
    examples=[CREATE_INCIDENT_ISSUSER_EXAMPLE]
)
class IncidentIssuserViewSet(BaseModelViewSet):
    queryset = IncidentIssuser.objects.all()
    serializer_class = IncidentIssuserSerializer


class IssuserDeviceViewSet(BaseModelViewSet):
    queryset = IssuserDevice.objects.all()
    serializer_class = IssuserDeviceSerializer
    http_method_names = ["post", "get", "put", "options"]

    def get_queryset(self):
        """We are accessing the devices for spefic issuser"""
        qs = self.queryset.filter(issuser_id=self.kwargs.get("issuser_pk", -1))
        if not qs.exists():
            raise NotFound(
                detail="Device not found to that issuser",
                code="no-device",
            )
        return qs

    def get_serializer_context(self):
        """we pass the issuser pk to device inorder to link the device with the issuser,
        if the issuser is not found HTTP404 will be returned"""

        kwargs = super().get_serializer_context()
        kwargs.update(kwargs=self.kwargs)
        return kwargs

@extend_schema_view(
    create=extend_schema(examples=[CREATE_INCIDENT_EXAMPLE]),
    update=extend_schema(examples=[PUT_INCIDENT_EXAMPLE])
)
class IncidentTrackingViewSet(BaseModelViewSet):
    """API endpoint methods for handling the Incident"""

    queryset = Incident.objects.all()
    serializer_class = IncidentSerializer
    filterset_fields = ["status", "type", "created_at"]
