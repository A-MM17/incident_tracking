from django.db import models


class IncidentType(models.TextChoices):
    """Here we have the issue/ticket/event type to make it easier to filter and cheating statistics"""

    ERROR = "error", "Ошибка"
    SUPPORT = "support", "поддержка"
    REQUEST = "request", "запрос"
    OTHER = "other", "иначе"


class IncidentStatus(models.TextChoices):
    """The status describes the flow of processing the user/system ticket
    1-firstly we have received the ticket
    2-we have viewed it but we didn't act yet (maybe we have other tickets to work with)
    3-we already trying to solve the issuse
    4-the issuse was solved but we need to test it, from user/system confimation
    5-the issuse is done, the user/system confirmed the issuse is done [maybe by api call or webhook]
    6-the user wanted to reopen the same issuse because wants to add some thing or there is something wrong
    7-there is an error with the solved issuse
    """

    RECEIVED = "received", "получено"
    VIEWED = "viwed", "посмотнро"
    INPROCESS = "inprocess", "в процессе"
    SOLVED = "solved", "решено"
    DONE = "done", "готово"
    ERROR = "error", "ошибка"
    REOPEND = "reopend", "вновь открыто"


class IssuserDeviceType(models.TextChoices):
    """here we have the types that could be linked to the issuser device, beacuse one issuser could have many devices
    so we are tracking them here, to make it easier to know where the issuse was reported, and that we could create statistics"""

    MOBILE = "mobile", "мобильный"
    PC = "pc", "ПК"
    API = "api", "api"
    OTHER = "other", "иначе"


# this is optional model so the issuser could have or not have a device for reporting an issuse, it is just for statistics purposes
class IssuserDevice(models.Model):
    """источник device"""

    ip = models.CharField(max_length=250, null=True, blank=True)
    type = models.CharField(max_length=150, choices=IssuserDeviceType.choices)
    issuser = models.ForeignKey(
        "IncidentIssuser", on_delete=models.DO_NOTHING, related_name="devices"
    )  # o-to-m
    # blocked, active, ... some other fields go within business logic

    def __str__(self) -> str:
        return f"#{self.id} [{self.type}] for <{self.issuser}> ip:{self.ip}"


class IncidentIssuserType(models.TextChoices):
    """here we have the type of the Issuser"""

    OPERATOR = "operator", "оператор"
    MONITORING = "monitoring", "мониторинг"
    PARTNER = "partner", "партнер"


class IncidentIssuser(models.Model):
    """источник"""

    name = models.CharField(max_length=250)
    email = models.EmailField(blank=True, null=True)
    type = models.CharField(max_length=20, choices=IncidentIssuserType.choices)

    def __str__(self) -> str:
        return self.name


class Incident(models.Model):
    description = models.TextField(verbose_name="описание")
    type = models.CharField(
        max_length=20,
        verbose_name="Тип",
        choices=IncidentType.choices,
        default=IncidentType.SUPPORT,
    )
    status = models.CharField(
        max_length=20,
        verbose_name="статус",
        choices=IncidentStatus.choices,
        default=IncidentStatus.RECEIVED,
    )
    issuser = models.ForeignKey(
        "IncidentIssuser",
        verbose_name="источник",
        on_delete=models.DO_NOTHING,
        related_name="incidents",
    )  # o-to-m
    created_at = models.DateTimeField(
        verbose_name="время создания",
        auto_now_add=True,
    )
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"#{self.id}:[{self.issuser}] {self.status}: {self.description}"
