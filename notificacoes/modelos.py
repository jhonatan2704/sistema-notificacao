"""Modelos de domínio do sistema de notificação."""
from __future__ import annotations

import uuid
from dataclasses import dataclass
from datetime import datetime
from enum import Enum


class Prioridade(Enum):
    BAIXA = 1
    NORMAL = 2
    ALTA = 3


class StatusNotificacao(Enum):
    CRIADA = "CRIADA"
    ENVIANDO = "ENVIANDO"
    ENTREGUE = "ENTREGUE"
    FALHA = "FALHA"


@dataclass(frozen=True)
class Destinatario:
    nome: str
    email: str | None = None
    telefone: str | None = None
    token_push: str | None = None


@dataclass(frozen=True)
class ResultadoEnvio:
    sucesso: bool
    detalhe: str
    temporario: bool = False  # True = falha transitória (vale tentar de novo)


@dataclass(frozen=True)
class RegistroStatus:
    status: StatusNotificacao
    momento: datetime
    detalhe: str


class Notificacao:
    """Mensagem a ser entregue. Compõe o seu próprio histórico de status."""

    def __init__(self, destinatario: Destinatario, assunto: str, mensagem: str,
                 prioridade: Prioridade = Prioridade.NORMAL) -> None:
        self.id: str = uuid.uuid4().hex[:8]
        self.destinatario = destinatario
        self.assunto = assunto
        self.mensagem = mensagem
        self.prioridade = prioridade
        self.status = StatusNotificacao.CRIADA
        self.tentativas: int = 0
        self.criada_em: datetime = datetime.now()
        self.historico: list[RegistroStatus] = [
            RegistroStatus(StatusNotificacao.CRIADA, self.criada_em, "notificação criada")
        ]

    def mudar_status(self, novo: StatusNotificacao, detalhe: str = "") -> None:
        self.status = novo
        self.historico.append(RegistroStatus(novo, datetime.now(), detalhe))

    def registrar_tentativa(self) -> None:
        self.tentativas += 1
