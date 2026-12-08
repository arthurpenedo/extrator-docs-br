import pytest

from extrator_docs_br.validadores import dados_linha_digitavel


@pytest.mark.parametrize("texto", ["", "123", None, "1" * 46, "1" * 48])
def test_dados_linha_digitavel_recusa_linha_sem_47_digitos(texto):
    with pytest.raises(ValueError, match="47 dígitos"):
        dados_linha_digitavel(texto)
