import pytest

from extrator_docs_br.validadores import (
    completar_chave_nfe,
    completar_cnpj,
    completar_cpf,
)


@pytest.mark.parametrize("funcao, base", [
    (completar_cpf, "12"),
    (completar_cpf, "abcdefghi"),
    (completar_cpf, None),
    (completar_cnpj, "1234567800019"),
    (completar_cnpj, "12.345.678/0001"),
    (completar_chave_nfe, "1"),
    (completar_chave_nfe, "3" * 44),
])
def test_completar_recusa_base_com_tamanho_ou_caractere_errado(funcao, base):
    with pytest.raises(ValueError, match="a base precisa ter exatamente"):
        funcao(base)


def test_completar_continua_funcionando_com_base_certa():
    assert completar_cpf("529982247") == "52998224725"
