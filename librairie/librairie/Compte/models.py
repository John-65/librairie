from django.db import models
from django.contrib.auth.models import AbstractUser


class Utilisateur(AbstractUser):
    ROLE = [("utilisateur","user"),("admin","administateur")]
    email = models.EmailField(unique=True)
    STATUTS = [('actif', 'Actif'), ('banni', 'Banni')]

    role = models.CharField(max_length=10, choices=ROLE, default='user')
    statut = models.CharField(max_length=10,choices=STATUTS,default="actif")




# Create your models here.
