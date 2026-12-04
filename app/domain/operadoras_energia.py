"""Autor: Jairo Costa da Cunha Junior | Módulo: operadoras de energia CT005–CT008 | Requisito: RF1.8"""
from app.domain.common import filter_records as filter_common, soft_delete_record, toggle_status, update_record, validate_required, validate_unique_cnpj

REQUIRED = ("razao_social", "cnpj", "telefone", "email", "endereco")


def validate(record, records=(), references=(), current_id=None):
    return validate_required(record, REQUIRED) + validate_unique_cnpj(record, records, current_id)


def filter_records(records, query="", status="", reference_id=""):
    return filter_common(records, ("razao_social", "cnpj"), query, status)


def history_for(records, entity_id):
    return []


def update(record, changes, now, user):
    return update_record(record, changes, now, user)


def change_status(record, now, user):
    return toggle_status(record, now, user)


def soft_delete(record, now, user):
    return soft_delete_record(record, now, user)
