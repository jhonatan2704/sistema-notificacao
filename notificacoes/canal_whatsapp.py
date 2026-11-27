"""Exemplo de extensão: novo canal SEM alterar Notificador, Canal nem os demais canais."""
from __future__ import annotations

from .canais import Canal
from .modelos import Notificacao, ResultadoEnvio
from .notificadores import Notificador


class CanalWhatsApp(Canal):
    @property
    def nome(self) -> str:
        return "WhatsApp"

    def enviar(self, n: Notificacao) -> ResultadoEnvio:
        if not n.destinatario.telefone:
            return ResultadoEnvio(False, "destinatário sem telefone cadastrado")
        print(f"      [WHATSAPP] -> {n.destinatario.telefone} | {n.mensagem[:40]}")
        return ResultadoEnvio(True, "mensagem entregue ao WhatsApp")


class NotificadorWhatsApp(Notificador):
    def criar_canal(self) -> Canal:
        return CanalWhatsApp()
