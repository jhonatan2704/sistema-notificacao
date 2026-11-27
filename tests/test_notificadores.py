import unittest

from notificacoes.canais import CanalEmail, CanalPush, CanalSms
from notificacoes.decoradores import CanalComLog, CanalComRetry
from notificacoes.modelos import Destinatario, Notificacao, StatusNotificacao
from notificacoes.notificadores import NotificadorEmail, NotificadorPush, NotificadorSms

ANA = Destinatario("Ana", "ana@x.com", "+55 85 90000-0000", "tk1")
SEM_TOKEN = Destinatario("Bruno", "b@x.com", "+55 85 91111-1111")


class TestFactoryMethod(unittest.TestCase):
    def test_cada_notificador_cria_o_canal_correto(self):
        self.assertIsInstance(NotificadorEmail().criar_canal(), CanalComLog)
        self.assertIsInstance(NotificadorEmail().criar_canal()._canal, CanalEmail)
        self.assertIsInstance(NotificadorSms().criar_canal()._canal, CanalSms)
        self.assertIsInstance(NotificadorPush().criar_canal(), CanalPush)

    def test_entrega_com_sucesso(self):
        n = Notificacao(ANA, "a", "m")
        self.assertTrue(NotificadorPush().notificar(n).sucesso)
        self.assertEqual(n.status, StatusNotificacao.ENTREGUE)

    def test_falha_definitiva_sem_token(self):
        n = Notificacao(SEM_TOKEN, "a", "m")
        self.assertFalse(NotificadorPush().notificar(n).sucesso)
        self.assertEqual(n.status, StatusNotificacao.FALHA)


class TestDecoratorRetry(unittest.TestCase):
    def test_retry_recupera_falha_temporaria(self):
        n = Notificacao(ANA, "a", "m")
        self.assertTrue(NotificadorSms(falhas_simuladas=2).notificar(n).sucesso)
        self.assertEqual(n.tentativas, 3)

    def test_retry_esgota_tentativas(self):
        n = Notificacao(ANA, "a", "m")
        self.assertFalse(NotificadorSms(falhas_simuladas=5).notificar(n).sucesso)
        self.assertEqual(n.tentativas, 3)
        self.assertEqual(n.status, StatusNotificacao.FALHA)


class TestExtensibilidade(unittest.TestCase):
    def test_novo_canal_sem_alterar_notificador(self):
        from notificacoes.canal_whatsapp import NotificadorWhatsApp
        n = Notificacao(ANA, "a", "m")
        self.assertTrue(NotificadorWhatsApp().notificar(n).sucesso)
        self.assertEqual(n.status, StatusNotificacao.ENTREGUE)


if __name__ == "__main__":
    unittest.main()
