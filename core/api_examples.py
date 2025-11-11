from drf_spectacular.utils import OpenApiExample

# Example for creating an incident
CREATE_INCIDENT_ISSUSER_EXAMPLE = OpenApiExample(
    'Create IncidentIssuser',
    summary='Создание нового инцидента',
    description='Пример запроса для создания инцидента',
    request_only=True,
    value={
        "name": "Jhon",
        "email": "some@email.com", #optinal
        "type": "operator"
    }
)

# Example for creating an incident
CREATE_INCIDENT_EXAMPLE = OpenApiExample(
    'Create Incident',
    summary='Создание нового инцидента',
    description='Пример запроса для создания инцидента',
    request_only=True,
    value={
        "status": "received",
        "type": "support",
        "description": "some desc...",
        'issuser': 1
    }
)


PUT_INCIDENT_EXAMPLE = OpenApiExample(
    'Edit Incident status',
    summary='Изменить статус инцидента',
    description='Пример запроса для статуса инцидента',
    request_only=True,
    value={
        "status": "done",
    }
)
