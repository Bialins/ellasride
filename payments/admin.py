from django.contrib import admin
from .models import Pagamento


@admin.register(Pagamento)
class PagamentoAdmin(admin.ModelAdmin):
    list_display = (
        'pagamento_id',
        'solicitacao',
        'valor_total',
        'forma_pagamento',
        'status_pagamento',
        'data_hora_pagamento',
    )

    list_filter = ('status_pagamento', 'forma_pagamento', 'data_hora_pagamento')
    search_fields = ('solicitacao__carona__origem', 'solicitacao__carona__destino')
    ordering = ('-data_hora_pagamento',)
