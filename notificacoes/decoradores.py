"""Padrão Decorator: adiciona comportamento a qualquer Canal sem herdar de cada um."""
from __future__ import annotations

import time

from .canais import Canal
from .modelos import Notificacao, ResultadoEnvio


class CanalDecorator(Canal):
    def __init__(self, canal: Canal) -> None:
        self._canal = canal  # agregação: o decorador "embrulha" outro Canal

    @property
    def nome(self) -> str:
        return self._canal.nome

    def enviar(self, notificacao: Notificacao) -> ResultadoEnvio:
        return self._canal.enviar(notificacao)


class CanalComRetry(CanalDecorator):
    """Repete o envio quando a falha é temporária."""

    def __init__(self, canal: Canal, max_tentativas: int = 3, espera_s: float = 0.0) -> None:
        super().__init__(canal)
        self.max_tentativas = max_tentativas
        self.espera_s = espera_s

    def enviar(self, n: Notificacao) -> ResultadoEnvio:
        resultado = ResultadoEnvio(False, "nenhuma tentativa realizada")
        for tentativa in range(1, self.max_tentativas + 1):
            if tentativa > 1:
                n.registrar_tentativa()  # a 1ª já foi contada pelo Notificador
            resultado = self._canal.enviar(n)
            if resultado.sucesso or not resultado.temporario:
                return resultado
            print(f"      (tentativa {tentativa}/{self.max_tentativas} falhou: {resultado.detalhe})")
            time.sleep(self.espera_s)
        return ResultadoEnvio(False, f"{self.max_tentativas} tentativas esgotadas")


class CanalComLog(CanalDecorator):
    """Registra no console cada envio e seu resultado."""

    def enviar(self, n: Notificacao) -> ResultadoEnvio:
        print(f"      [LOG] enviando {n.id} via {self.nome}...")
        resultado = self._canal.enviar(n)
        print(f"      [LOG] resultado: {'OK' if resultado.sucesso else 'ERRO'} - {resultado.detalhe}")
        return resultado
