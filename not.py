from abc import ABC, abstractmethod
 
class Notificacao(ABC):
    @abstractmethod
    def enviar(self, mensagem):
        pass
 
class NotificacaoEmail(Notificacao):
    def enviar(self, mensagem):
        return f"[E-mail] Enviado para a caixa de entrada: {mensagem}"
 
class NotificacaoSMS(Notificacao):
    def enviar(self, mensagem):
        return f"[SMS] Mensagem de texto enviada: {mensagem}"
 
class NotificacaoPush(Notificacao):
    def enviar(self, mensagem):
        return f"[Push] Alerta no celular: {mensagem}"
 
for n in [NotificacaoEmail(), NotificacaoSMS(), NotificacaoPush()]:
    print(n.enviar("Sua aula começa às 14h"))