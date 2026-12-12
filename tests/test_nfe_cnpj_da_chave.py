from extrator_docs_br import extrair
from extrator_docs_br.validadores import completar_chave_nfe, completar_cnpj


def _chave(cnpj: str) -> str:
    # UF 35, AAMM 2612, CNPJ nas posições 6 a 20, resto zerado (modelo/série/número/código)
    return completar_chave_nfe("35" + "2612" + cnpj + "0" * 23)


def test_cnpj_do_emitente_vem_da_chave_quando_o_texto_nao_tem_o_segmento():
    cnpj = completar_cnpj("112223330001")
    chave = _chave(cnpj)
    dados = extrair(f"DANFE\nChave de acesso: {chave}\nValor total: 10,00", "nfe")
    assert dados["chave_acesso"] == chave
    assert dados["cnpj_emitente"] == cnpj


def test_cnpj_invalido_dentro_da_chave_nao_e_inventado():
    invalido = completar_cnpj("112223330001")[:-1] + "0"
    if invalido == completar_cnpj("112223330001"):
        invalido = invalido[:-1] + "1"
    dados = extrair(f"DANFE\nChave de acesso: {_chave(invalido)}", "nfe")
    assert "cnpj_emitente" not in dados
