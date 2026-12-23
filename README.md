# Automação de Atendimento com Python

Automação simples e prática para pequenos negócios: lê uma planilha de pedidos, gera **mensagens personalizadas de WhatsApp** (links `wa.me` prontos para enviar) e um **resumo do dia** com total de pedidos, valor e status.

É o tipo de automação que aplico para tirar trabalho manual repetitivo de salões, lojas, restaurantes e prestadores de serviço — sem custo de plataforma e sem depender de APIs pagas.

## O que faz

- 📋 Lê pedidos de um CSV (nome, telefone, produto, valor, status)
- 💬 Monta a mensagem certa para cada status: `recebido`, `pronto` ou `enviado`
- 🔗 Gera o link do WhatsApp com a mensagem já preenchida
- 📊 Resume o dia: quantidade de pedidos, valor total e contagem por status
- 🐍 Só biblioteca padrão do Python — nenhuma dependência para instalar

## Como usar

```bash
python src/automacao.py exemplos/pedidos.csv
```

Saída (exemplo):

```
Resumo do dia
Pedidos: 3
Valor total: R$ 498,80
Por status: enviado=1, pronto=1, recebido=1

Mensagens de WhatsApp prontas:
- Maria Silva (pronto): https://wa.me/5511987654321?text=Ol%C3%A1%2C%20Maria!...
```

## Formato da planilha

```csv
nome,telefone,produto,valor,status
Maria Silva,11 98765-4321,Kit de marmitas (5 un.),149.90,pronto
```

## Testes

```bash
python -m pytest tests/
```

## Autor

Filipe Correa — dados e automação com IA (Python • Databricks • Salesforce Agentforce)
[github.com/filipeaugustoc](https://github.com/filipeaugustoc)
