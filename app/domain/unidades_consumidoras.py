"""Autor: Jairo Costa da Cunha Junior | Módulo: unidades consumidoras CT001–CT004 | Requisitos: RF02004–RF02009"""
from app.domain.common import filter_records as filter_common, history_for as history_common, soft_delete_record, toggle_status, update_record, validate_required

REQUIRED = ("nome", "codigo_conta", "endereco", "cooperado_id")
EDITABLE = ("nome", "endereco", "cooperado_id")


def validate(record, records=(), references=(), current_id=None):
    errors = validate_required(record, REQUIRED)
    if record.get("codigo_conta") and any(row.get("codigo_conta") == record["codigo_conta"] and row.get("id") != current_id for row in records):
        errors.append("codigo_conta")
    if record.get("cooperado_id"):
        cooperado = next((row for row in references if str(row.get("id")) == str(record["cooperado_id"])), None)
        if not cooperado or cooperado.get("status") != "Ativo":
            errors.append("cooperado_id")
    return errors


def filter_records(records, query="", status="", reference_id=""):
    return filter_common(records, ("codigo_conta", "nome", "endereco"), query, status, reference_id)


def history_for(records, entity_id):
    return history_common(records, "uc_id", entity_id)


def update(record, changes, now, user):
    return update_record(record, changes, now, user, EDITABLE)


def change_status(record, now, user):
    return toggle_status(record, now, user)


def soft_delete(record, now, user):
    return soft_delete_record(record, now, user)
