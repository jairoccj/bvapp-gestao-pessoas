"""Autor: Jairo Costa da Cunha Junior | Módulo: relógio injetável CT001–CT012 | Requisitos: RF02008, RF02009, RF1.8, RF02017"""
from datetime import datetime, timezone


class Clock:
    def now(self):
        return datetime.now(timezone.utc)
