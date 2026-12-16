import pytest

from extrator_docs_br import __version__
from extrator_docs_br.cli import main


def test_version_mostra_nome_e_versao_e_sai_com_0(capsys):
    with pytest.raises(SystemExit) as e:
        main(["--version"])
    assert e.value.code == 0
    assert capsys.readouterr().out.strip() == f"extrator-docs-br {__version__}"
