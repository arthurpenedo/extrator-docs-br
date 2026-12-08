import pytest

from extrator_docs_br.extrator import extrair


def test_extrair_tipo_desconhecido_levanta_erro_claro():
    with pytest.raises(ValueError, match="tipo desconhecido"):
        extrair("qualquer texto", tipo="xyz")


@pytest.mark.parametrize("valor", [None, 123, b"boleto"])
def test_extrair_com_texto_que_nao_e_str_devolve_vazio(valor):
    assert extrair(valor) == {}
