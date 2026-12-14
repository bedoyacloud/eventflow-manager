import uuid
from django.db import models
from django.contrib.auth.models import User

class DuenoInfo(models.Model):
    telefono = models.CharField(max_length=20)
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"Info de {self.usuario.username}"
