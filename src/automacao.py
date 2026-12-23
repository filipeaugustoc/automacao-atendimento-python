"""Automação de atendimento para pequenos negócios.

Lê uma planilha (CSV) de pedidos/clientes, monta mensagens personalizadas
de WhatsApp (links wa.me prontos para enviar) e gera um resumo do dia.

Sem dependências externas: só biblioteca padrão do Python.
"""
from __future__ import annotations

import csv
import re
import urllib.parse
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Pedido:
    nome: str
    telefone: str
    produto: str
    valor: float
    status: str


def limpar_telefone(telefone: str) -> str:
    """Mantém só dígitos e garante o código do Brasil (55)."""
    digitos = re.sub(r"\D", "", telefone or "")
    if digitos and not digitos.startswith("55"):
        digitos = "55" + digitos
    return digitos


def formatar_valor(valor: float) -> str:
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def ler_pedidos(caminho: str | Path) -> list[Pedido]:
    pedidos: list[Pedido] = []
    with open(caminho, newline="", encoding="utf-8-sig") as arquivo:
        for linha in csv.DictReader(arquivo):
            pedidos.append(
                Pedido(
                    nome=(linha.get("nome") or "").strip(),
                    telefone=limpar_telefone(linha.get("telefone") or ""),
                    produto=(linha.get("produto") or "").strip(),
                    valor=float(str(linha.get("valor") or "0").replace(",", ".")),
                    status=(linha.get("status") or "").strip().lower(),
                )
            )
    return pedidos


def mensagem_para(pedido: Pedido) -> str:
    primeiro_nome = pedido.nome.split()[0] if pedido.nome else "cliente"
    if pedido.status == "pronto":
        return (
            f"Olá, {primeiro_nome}! Seu pedido ({pedido.produto}) está pronto "
            f"para retirada. Valor: {formatar_valor(pedido.valor)}. "
            "Qualquer dúvida, é só chamar por aqui. Obrigado!"
        )
    if pedido.status == "enviado":
        return (
            f"Olá, {primeiro_nome}! Seu pedido ({pedido.produto}) foi enviado "
            "e está a caminho. Obrigado pela preferência!"
        )
    return (
        f"Olá, {primeiro_nome}! Recebemos seu pedido ({pedido.produto}) "
        f"no valor de {formatar_valor(pedido.valor)}. "
        "Assim que estiver pronto, avisamos por aqui."
    )


def link_whatsapp(pedido: Pedido) -> str:
    texto = urllib.parse.quote(mensagem_para(pedido))
    return f"https://wa.me/{pedido.telefone}?text={texto}"


def gerar_relatorio(pedidos: list[Pedido]) -> str:
    total = sum(p.valor for p in pedidos)
    por_status: dict[str, int] = {}
    for p in pedidos:
        por_status[p.status or "sem status"] = por_status.get(p.status or "sem status", 0) + 1
    linhas = [
        "Resumo do dia",
        f"Pedidos: {len(pedidos)}",
        f"Valor total: {formatar_valor(total)}",
        "Por status: " + ", ".join(f"{s}={n}" for s, n in sorted(por_status.items())),
        "",
        "Mensagens de WhatsApp prontas:",
    ]
    for p in pedidos:
        linhas.append(f"- {p.nome} ({p.status}): {link_whatsapp(p)}")
    return "\n".join(linhas)


if __name__ == "__main__":
    import sys

    caminho = sys.argv[1] if len(sys.argv) > 1 else "exemplos/pedidos.csv"
    print(gerar_relatorio(ler_pedidos(caminho)))
