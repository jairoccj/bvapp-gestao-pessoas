"""Autor: Jairo Costa da Cunha Junior | Módulo: repositório JSON CT001–CT012 | Requisitos: RF02004–RF02009, RF1.8, RF02017"""
import json
import os
import tempfile
from pathlib import Path


class JsonRepository:
    """Persist a JSON collection using UTF-8 and atomic replacement."""

    def __init__(self, path):
        self.path = Path(path)

    def load(self):
        if not self.path.exists():
            return []
        try:
            with self.path.open(encoding="utf-8") as stream:
                records = json.load(stream)
        except json.JSONDecodeError as error:
            raise ValueError(f"JSON inválido em {self.path}: {error.msg}") from error
        if not isinstance(records, list):
            raise ValueError(f"JSON inválido em {self.path}: esperada uma lista")
        return records

    def save(self, records):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        temporary = None
        try:
            with tempfile.NamedTemporaryFile(
                mode="w",
                encoding="utf-8",
                dir=self.path.parent,
                prefix=f".{self.path.name}-",
                suffix=".tmp",
                delete=False,
            ) as stream:
                temporary = stream.name
                json.dump(records, stream, ensure_ascii=False, indent=2)
                stream.flush()
                os.fsync(stream.fileno())
            os.replace(temporary, self.path)
        finally:
            if temporary and os.path.exists(temporary):
                os.unlink(temporary)
