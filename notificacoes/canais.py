"""Produtos concretos: canais de entrega (simulados, sem rede)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from .modelos import Notificacao, ResultadoEnvio


class Canal(ABC):
    """Interface do PRODUTO no Factory Method."""

    @property
    @abstractmethod
    def nome(self) -> str: ...

    @abstractmethod
    def enviar(self, notificacao: Notificacao) -> ResultadoEnvio: ...


class CanalEmail(Canal):
    def __init__(self, servidor_smtp: str = "smtp.exemplo.com", porta: int = 587,
                 remetente: str = "no-reply@exemplo.com") -> None:
        self.servidor_smtp = servidor_smtp
        self.porta = porta
        self.remetente = remetente

    @property
    def nome(self) -> str:
        return "E-mail"

    def enviar(self, n: Notificacao) -> ResultadoEnvio:
        if not n.destinatario.email:
            return ResultadoEnvio(False, "destinatário sem e-mail cadastrado")
        print(f"      [SMTP {self.servidor_smtp}:{self.porta}] "
              f"{self.remetente} -> {n.destinatario.email} | assunto: {n.assunto}")
        return ResultadoEnvio(True, "e-mail aceito pelo servidor SMTP")


class CanalSms(Canal):
    def __init__(self, gateway: str = "gateway-sms.exemplo.com",
                 falhas_simuladas: int = 0) -> None:
        self.gateway = gateway
        self._falhas_restantes = falhas_simuladas  # simula instabilidade da operadora

    @property
    def nome(self) -> str:
        return "SMS"

    def enviar(self, n: Notificacao) -> ResultadoEnvio:
        if not n.destinatario.telefone:
            return ResultadoEnvio(False, "destinatário sem telefone cadastrado")
        if self._falhas_restantes > 0:
            self._falhas_restantes -= 1
            return ResultadoEnvio(False, "gateway SMS indisponível (timeout)", temporario=True)
        print(f"      [SMS {self.gateway}] -> {n.destinatario.telefone} | {n.mensagem[:40]}")
        return ResultadoEnvio(True, "SMS entregue à operadora")


class CanalPush(Canal):
    def __init__(self, plataforma: str = "FCM") -> None:
        self.plataforma = plataforma

    @property
    def nome(self) -> str:
        return "Push"

    def enviar(self, n: Notificacao) -> ResultadoEnvio:
        if not n.destinatario.token_push:
            return ResultadoEnvio(False, "destinatário sem token de push (app não instalado)")
        print(f"      [PUSH {self.plataforma}] token={n.destinatario.token_push} | {n.assunto}")
        return ResultadoEnvio(True, "push enviado ao dispositivo")
