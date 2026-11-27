# Sistema de Notificação (Factory Method + Decorator)

Prova de conceito do trabalho de UML avançada e Padrões de Projeto.
Envio simulado de notificações por **E-mail**, **SMS** e **Push**.

- **Factory Method (criacional)** – `Notificador.criar_canal()` (implementado e demonstrado)
- **Decorator (estrutural)** – `CanalComRetry` e `CanalComLog` envolvem qualquer `Canal`

## Requisitos
Python 3.10 ou superior. Nenhuma dependência externa.

## Executar
```bash
python main.py                  # demonstração em console
python -m unittest -v           # testes automatizados
```

## Estrutura
```
notificacoes/
  modelos.py         Notificacao, Destinatario, ResultadoEnvio, enums
  canais.py          Canal (Product) + CanalEmail/Sms/Push
  decoradores.py     CanalDecorator, CanalComRetry, CanalComLog
  notificadores.py   Notificador (Creator) + NotificadorEmail/Sms/Push
  canal_whatsapp.py  Exemplo de extensão (novo canal sem alterar o resto)
main.py              Cliente / demonstração
tests/               Testes unitários
```
