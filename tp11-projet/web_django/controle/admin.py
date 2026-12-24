from django.contrib import admin
from .models import Prediction
@admin.register(Prediction)
class PredictionAdmin(admin.ModelAdmin):
 list_display=("id_requete","fraude","probabilite","version_modele","cree_le")
