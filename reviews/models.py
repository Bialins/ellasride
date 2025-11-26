from django.db import models
from accounts.models import Usuaria  
from rides.models import Carona      

class Avaliacao(models.Model):
    avaliacao_id = models.AutoField(primary_key = True)
    viagem = models.ForeignKey(Carona, on_delete=  models.CASCADE)  
    avaliadora = models.ForeignKey(
        Usuaria,
        on_delete=models.CASCADE,
        related_name='avaliacoes_realizadas'
    )
    avaliada = models.ForeignKey(
        Usuaria,
        on_delete=models.CASCADE,
        related_name='avaliacoes_recebidas'
    )
    nota = models.IntegerField()
    comentario = models.TextField(blank=True, null=True)
    data_avaliacao = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"Avaliação {self.avaliacao_id} - Nota {self.nota}"
