from django.db import models
class Prediction(models.Model):
 montant=models.FloatField(); anciennete=models.IntegerField(); freq_24h=models.IntegerField(); nuit=models.IntegerField()
 fraude=models.BooleanField(); probabilite=models.FloatField(); version_modele=models.CharField(max_length=32); id_requete=models.CharField(max_length=32); cree_le=models.DateTimeField(auto_now_add=True)
 def __str__(self): return f'{self.id_requete} ? {self.probabilite:.4f}'
