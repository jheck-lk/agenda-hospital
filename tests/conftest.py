import os
import sys

import pytest

# Permite importar database e crud a partir da raiz do projeto
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import database  # noqa: E402


@pytest.fixture(autouse=True)
def banco_temporario(tmp_path, monkeypatch):
    """Cada teste usa um banco novo e vazio, fora da pasta do projeto."""
    monkeypatch.setenv("AGENDA_DB", str(tmp_path / "teste.db"))
    database.criar_banco()
