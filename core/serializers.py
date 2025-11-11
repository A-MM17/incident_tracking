from django.shortcuts import get_object_or_404
from core.models import Incident, IncidentIssuser, IssuserDevice
from rest_framework import serializers
from rest_framework.exceptions import ValidationError


class IncidentIssuserSerializer(serializers.ModelSerializer):
    devices = serializers.ListSerializer(
        child=serializers.StringRelatedField(), required=False, read_only=True
    )

    class Meta:
        model = IncidentIssuser
        fields = ["id", "name", "email", "type", "type_dispaly", "devices"]
        extra_kwargs = {
            "type_dispaly": {"source": "get_type_display", "read_only": True}
        }


class IssuserDeviceSerializer(serializers.ModelSerializer):
    default_error_messages = {"no-issuser": "the issuser id must be passed."}

    issuser = serializers.StringRelatedField()

    class Meta:
        model = IssuserDevice
        fields = ["id", "ip", "type", "type_dispaly", "issuser"]
        extra_kwargs = {"type_dispaly": {"source": "get_type_display"}}

    def save(self):
        """We passing the issuser_pk to model create/update from the view.kwargs, because it must be existed in the view
        otherwise HTTP404 will be returned"""
        issuser_pk = self.context["kwargs"].get("issuser_pk")
        if not issuser_pk:
            # we raise APIException if no issuser_id was passed
            self.fail("issuser-must-be-present")
        # we raise 404 APIException if the issuser id is not valid
        issuser = get_object_or_404(id=issuser_pk, klass=IncidentIssuser)
        self.validated_data["issuser"] = issuser
        return super().save()


class IncidentSerializer(serializers.ModelSerializer):
    """Main Serializer for Returning-Creating-Updating the model instance of Incident.
    we are recieving some fields like [status,type] beacuse we could use this serializer with client to update this field
    """

    def create(self, validated_data):
        issuser = validated_data.get('issuser')
        if not issuser:
            raise ValidationError({'issuser': 'issuser is must be passed'}, code='create-no-issuser')
        return super().create(validated_data)

    def update(self, instance, validated_data):
        """we allow to update the status only not any other fields"""
        return super().update(instance, {"status": validated_data.get("status", instance.status)})

    class Meta:
        model = Incident
        fields = [
            "id",
            "description",
            "status",
            "type",
            "issuser",
            "status_display",
            "type_display",
            "created_at",
            "updated_at",
        ]
        extra_kwargs = {
            "type_display": {"source": "get_type_display"},
            "status_display": {"source": "get_status_display"},
            'description': {"required": False, 'initial':""},
            'issuser': {"required": False}
        }

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
            "type_display",
            "status_display",
        ]
