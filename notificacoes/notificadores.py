"""Padrão Factory Method: o Notificador (Creator) delega às subclasses a escolha do Canal."""
from __future__ import annotations

from abc import ABC, abstractmethod

from .canais import Canal, CanalEmail, CanalPush, CanalSms
from .decoradores import CanalComLog, CanalComRetry
from .modelos import Notificacao, ResultadoEnvio, StatusNotificacao


class Notificador(ABC):
    """CREATOR: contém a lógica comum e declara o factory method."""

    @abstractmethod
    def criar_canal(self) -> Canal:
        """FACTORY METHOD: cada subclasse decide qual Canal instanciar."""

    def notificar(self, notificacao: Notificacao) -> ResultadoEnvio:
        canal = self.criar_canal()  # <- não sabe qual classe concreta recebeu
        notificacao.mudar_status(StatusNotificacao.ENVIANDO, f"via {canal.nome}")
        notificacao.registrar_tentativa()  # 1ª tentativa (retentativas ficam com o Decorator)

        resultado = canal.enviar(notificacao)

        if resultado.sucesso:
            notificacao.mudar_status(StatusNotificacao.ENTREGUE, resultado.detalhe)
        else:
            notificacao.mudar_status(StatusNotificacao.FALHA, resultado.detalhe)
        return resultado


class NotificadorEmail(Notificador):
    def criar_canal(self) -> Canal:
        return CanalComLog(CanalEmail())


class NotificadorSms(Notificador):
    def __init__(self, falhas_simuladas: int = 0) -> None:
        self._falhas = falhas_simuladas

    def criar_canal(self) -> Canal:
        return CanalComRetry(CanalSms(falhas_simuladas=self._falhas), max_tentativas=3)


class NotificadorPush(Notificador):
    def criar_canal(self) -> Canal:
        return CanalPush()
