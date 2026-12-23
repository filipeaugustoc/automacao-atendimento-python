import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from automacao import Pedido, formatar_valor, limpar_telefone, link_whatsapp, mensagem_para


def test_limpar_telefone_adiciona_codigo_do_brasil():
    assert limpar_telefone("(11) 98765-4321") == "5511987654321"
    assert limpar_telefone("5511987654321") == "5511987654321"


def test_formatar_valor():
    assert formatar_valor(149.9) == "R$ 149,90"
    assert formatar_valor(1234.56) == "R$ 1.234,56"


def test_mensagem_pedido_pronto():
    pedido = Pedido("Maria Silva", "5511987654321", "Kit de marmitas", 149.90, "pronto")
    mensagem = mensagem_para(pedido)
    assert "Maria" in mensagem
    assert "pronto" in mensagem
    assert "R$ 149,90" in mensagem


def test_link_whatsapp():
    pedido = Pedido("Ana Costa", "5511965432109", "Pedido #1234", 259.90, "enviado")
    link = link_whatsapp(pedido)
    assert link.startswith("https://wa.me/5511965432109?text=")
