"""Demonstração em console do Sistema de Notificação (Factory Method + Decorator)."""
from notificacoes.modelos import Destinatario, Notificacao, Prioridade
from notificacoes.notificadores import (Notificador, NotificadorEmail,
                                        NotificadorPush, NotificadorSms)


def obter_notificador(tipo: str) -> Notificador:
    """O cliente só conhece a abstração Notificador."""
    if tipo == "email":
        return NotificadorEmail()
    if tipo == "sms":
        return NotificadorSms(falhas_simuladas=2)  # 2 falhas e sucesso na 3ª tentativa
    if tipo == "push":
        return NotificadorPush()
    raise ValueError(f"canal desconhecido: {tipo}")


def main() -> None:
    ana = Destinatario("Ana", email="ana@exemplo.com", telefone="+55 85 99999-1111",
                       token_push="tk_ana_123")
    bruno = Destinatario("Bruno", email="bruno@exemplo.com", telefone="+55 85 98888-2222")

    cenarios = [
        ("email", ana, "Pedido confirmado", "Seu pedido #123 foi confirmado."),
        ("sms", ana, "Código de acesso", "Seu código de verificação é 482910."),
        ("push", bruno, "Promoção", "Frete grátis hoje!"),
    ]

    for tipo, dest, assunto, msg in cenarios:
        print(f"\n=== Canal: {tipo.upper()} | destinatário: {dest.nome} ===")
        notificacao = Notificacao(dest, assunto, msg, Prioridade.ALTA)
        resultado = obter_notificador(tipo).notificar(notificacao)
        print(f"  -> status final: {notificacao.status.value} "
              f"| tentativas: {notificacao.tentativas} | {resultado.detalhe}")
        print("  histórico: " + " > ".join(r.status.value for r in notificacao.historico))


if __name__ == "__main__":
    main()
