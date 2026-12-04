"""Autor: Jairo Costa da Cunha Junior | Módulo: rotas de entidades CT001–CT012 | Requisitos: RF02004–RF02009, RF1.8, RF02017"""
from copy import deepcopy
from uuid import uuid4
from flask import Blueprint, current_app, flash, redirect, render_template, request, url_for
from app.auth import active_user
from app.storage.json_repository import JsonRepository
from app.domain import operadoras_energia, prestadores_servicos, unidades_consumidoras

CONFIG = {
    "unidades-consumidoras": ("unidades_consumidoras", "Unidades Consumidoras", unidades_consumidoras,
        [("codigo_conta", "Código da conta"), ("nome", "Nome / apelido"), ("endereco", "Endereço"), ("cooperado_id", "Cooperado responsável", "cooperados")]),
    "operadoras-energia": ("operadoras_energia", "Operadoras de Energia", operadoras_energia,
        [("razao_social", "Razão social"), ("cnpj", "CNPJ"), ("telefone", "Telefone"), ("email", "E-mail"), ("endereco", "Endereço"), ("site", "Site"), ("codigo_aneel", "Código ANEEL"), ("observacoes", "Observações")]),
    "prestadores-servicos": ("prestadores_servicos", "Prestadores de Serviços", prestadores_servicos,
        [("cnpj", "CNPJ"), ("razao_social", "Razão social"), ("telefone", "Telefone"), ("email", "E-mail"), ("endereco", "Endereço"), ("site", "Site"), ("chave_pix", "Chave PIX")]),
}


def get_repo(collection):
    return JsonRepository(current_app.config["DATA_DIR"] / f"{collection}.json")


def get_references(name):
    return JsonRepository(current_app.config["DATA_DIR"] / f"{name}.json").load()


def now_iso():
    return current_app.config["CLOCK"]().isoformat(timespec="seconds")


def current_user():
    return active_user()


def find_record(records, record_id):
    return next((row for row in records if row["id"] == record_id), None)


def replace_record(repo, records, record_id, replacement):
    repo.save([replacement if row["id"] == record_id else row for row in records])


def make_blueprint(slug):
    collection, title, domain, fields = CONFIG[slug]
    blueprint = Blueprint(collection, __name__)

    @blueprint.get("/")
    def index():
        records = get_repo(collection).load()
        references = get_references("cooperados") if slug == "unidades-consumidoras" else []
        query = request.args.get("q", "")
        status = request.args.get("status", "")
        reference_id = request.args.get("cooperado_id", "")
        records = domain.filter_records(records, query, status, reference_id)
        for record in records:
            record["cooperado_nome"] = next((ref["nome"] for ref in references if str(ref["id"]) == str(record.get("cooperado_id"))), "")
        return render_template("entities/list.html", title=title, slug=slug, records=records, fields=fields, query=query, status=status, references=references)

    @blueprint.route("/novo", methods=["GET", "POST"])
    def create():
        references = get_references("cooperados") if slug == "unidades-consumidoras" else []
        errors, values = [], {}
        if request.method == "POST":
            values = request.form.to_dict()
            values["id"] = uuid4().hex
            values["status"] = "Ativo"
            records = get_repo(collection).load()
            errors = domain.validate(values, records, references)
            if errors:
                return render_template("entities/form.html", title=title, slug=slug, fields=fields, values=values, errors=errors, references=references), 400
            if slug == "unidades-consumidoras":
                values["cooperado_nome"] = next(ref["nome"] for ref in references if str(ref["id"]) == str(values["cooperado_id"]))
            records.append(values)
            get_repo(collection).save(records)
            messages = {
                "unidades-consumidoras": "Unidade consumidora cadastrada com sucesso",
                "operadoras-energia": "Operadora de energia cadastrada com sucesso",
                "prestadores-servicos": "Prestador de serviços cadastrado com sucesso",
            }
            flash(messages[slug], "success")
            return redirect(url_for(f"{collection}.index"))
        return render_template("entities/form.html", title=title, slug=slug, fields=fields, values=values, errors=errors, references=references)

    @blueprint.get("/<record_id>")
    def detail(record_id):
        records = get_repo(collection).load()
        record = find_record(records, record_id)
        if not record:
            return "Registro não encontrado", 404
        extra = []
        if slug == "unidades-consumidoras":
            extra = domain.history_for(get_references("rateios_uc"), record_id)
        elif slug == "prestadores-servicos":
            extra = domain.history_for(get_references("ordens_servico_ref"), record_id)
        return render_template("entities/detail.html", title=title, slug=slug, record=record, extra=extra)

    @blueprint.route("/<record_id>/editar", methods=["GET", "POST"])
    def edit(record_id):
        repo = get_repo(collection)
        records = repo.load()
        record = find_record(records, record_id)
        if not record:
            return "Registro não encontrado", 404
        references = get_references("cooperados") if slug == "unidades-consumidoras" else []
        errors = []
        values = deepcopy(record)
        if request.method == "POST":
            changes = request.form.to_dict()
            candidate = {**record, **changes}
            errors = domain.validate(candidate, records, references, current_id=record_id)
            if errors:
                values = candidate
                return render_template("entities/form.html", title=title, slug=slug, fields=fields, values=values, errors=errors, references=references), 400
            updated = domain.update(record, changes, now_iso(), current_user())
            if slug == "unidades-consumidoras":
                updated["cooperado_nome"] = next(ref["nome"] for ref in references if str(ref["id"]) == str(updated["cooperado_id"]))
            replace_record(repo, records, record_id, updated)
            flash("Dados atualizados com sucesso", "success")
            return redirect(url_for(f"{collection}.detail", record_id=record_id))
        return render_template("entities/form.html", title=title, slug=slug, fields=fields, values=values, errors=errors, references=references)

    @blueprint.post("/<record_id>/status")
    def change_status(record_id):
        repo = get_repo(collection)
        records = repo.load()
        record = find_record(records, record_id)
        if not record:
            return "Registro não encontrado", 404
        updated = domain.change_status(record, now_iso(), current_user())
        replace_record(repo, records, record_id, updated)
        flash("Status atualizado com sucesso", "success")
        return redirect(url_for(f"{collection}.detail", record_id=record_id))

    @blueprint.post("/<record_id>/excluir")
    def delete(record_id):
        repo = get_repo(collection)
        records = repo.load()
        record = find_record(records, record_id)
        if not record:
            return "Registro não encontrado", 404
        deleted = domain.soft_delete(record, now_iso(), current_user())
        replace_record(repo, records, record_id, deleted)
        flash("Registro excluído", "success")
        return redirect(url_for(f"{collection}.index"))

    return blueprint
