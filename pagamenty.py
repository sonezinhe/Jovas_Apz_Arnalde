from abc import ABC, abstractmethod
 
class Pagamento(ABC):
    @abstractmethod
    def processar_pagamento(self, valor):
        pass
 
class PagamentoCartao(Pagamento):
    def processar_pagamento(self, valor):
        return f"Pagamento de R$ {valor:.2f} no cartão aprovado."
 
class PagamentoPix(Pagamento):
    def processar_pagamento(self, valor):
        return f"Pix de R$ {valor:.2f} recebido na hora."
 
for pag in [PagamentoCartao(), PagamentoPix()]:
    print(pag.processar_pagamento(100))