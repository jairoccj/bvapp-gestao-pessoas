"""Autor: Jairo Costa da Cunha Junior | Módulo: regras comuns CT001–CT012 | Requisitos: RF02004–RF02009, RF1.8, RF02017"""
from copy import deepcopy


def validate_required(record, required):
    return [field for field in required if not str(record.get(field, "") or "").strip()]


def normalized_cnpj(value):
    return "".join(character for character in str(value or "") if character.isdigit())


def validate_unique_cnpj(record, records, current_id=None):
    cnpj = normalized_cnpj(record.get("cnpj"))
    if cnpj and any(
        (current_id is None or row.get("id") != current_id)
        and normalized_cnpj(row.get("cnpj")) == cnpj
        for row in records
    ):
        return ["cnpj"]
    return []


def filter_records(records, searchable, query="", status="", reference_id=""):
    term = str(query or "").strip().casefold()
    output = []
    for row in records:
        if row.get("excluido"):
            continue
        if term and not any(term in str(row.get(field, "")).casefold() for field in searchable):
            continue
        if status and row.get("status", "Ativo") != status:
            continue
        if reference_id and str(row.get("cooperado_id", "")) != str(reference_id):
            continue
        output.append(row)
    return output


def history_for(records, foreign_key, entity_id):
    return [row for row in records if str(row.get(foreign_key, "")) == str(entity_id)]


def update_record(record, changes, now, user, allowed=None):
    updated = deepcopy(record)
    for field, value in changes.items():
        if allowed is None or field in allowed:
            updated[field] = value
    updated["atualizado_em"] = now
    updated["atualizado_por"] = user
    return updated


def toggle_status(record, now, user):
    updated = deepcopy(record)
    updated["status"] = "Inativo" if updated.get("status", "Ativo") == "Ativo" else "Ativo"
    updated["status_alterado_em"] = now
    updated["status_alterado_por"] = user
    return updated


def soft_delete_record(record, now, user):
    updated = deepcopy(record)
    updated.update(excluido=True, excluido_em=now, excluido_por=user)
    return updated
