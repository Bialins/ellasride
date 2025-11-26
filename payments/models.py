from django.db import models
from rides.models import SolicitacaoDeVaga


class Pagamento(models.Model):
    pagamento_id = models.AutoField(primary_key=True)
    solicitacao = models.ForeignKey(
        SolicitacaoDeVaga,
        on_delete=models.CASCADE,
        related_name='pagamentos'
    )
    valor_total = models.DecimalField(max_digits=8, decimal_places=2)
    forma_pagamento = models.CharField(max_length=50)
    data_hora_pagamento = models.DateTimeField(auto_now_add=True)
    status_pagamento = models.CharField(max_length=20)

    def __str__(self):
        return f"Pagamento {self.pagamento_id} - {self.status_pagamento}"
