# BVApp — Gestão de Entidades

Projeto didático em Flask para os cenários CT001–CT012 de Unidades Consumidoras, Operadoras de Energia e Prestadores de Serviços. O escopo cobre RF02004–RF02009, a rastreabilidade local RF1.8 e RF02017.

## Requisitos e instalação

Python 3.11 ou mais recente.

```bash
uv sync --group dev
# ou
python -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
```

## Executar a aplicação

```bash
.venv/bin/python run.py
```

A aplicação fica em `http://127.0.0.1:5000`. Ela cria arquivos JSON em `data/runtime/` copiando os seeds da primeira execução. Os dados de execução são locais e não devem ser usados como base compartilhada.

## Executar testes

```bash
.venv/bin/python -m pytest
.venv/bin/python -m pytest --headless -v
```

Os testes Selenium usam Chrome ou Chromium e ChromeDriver compatíveis, pelo Selenium Manager ou informados por `--driver-path`. Para instalação local fora do PATH, configure `BVAPP_CHROME_BINARY` e `CHROMEDRIVER`. O servidor Werkzeug de teste usa porta livre e `tmp_path` separa os arquivos de cada teste. `clock` é injetável e os testes usam uma data fixa. Não há esperas fixas: a interação Selenium usa `WebDriverWait`.

## Estrutura

- `app/domain/`: validações, filtros, auditoria e histórico em funções sem Flask ou I/O.
- `app/storage/json_repository.py`: JSON UTF-8, escrita temporária e substituição atômica.
- `app/routes/`: páginas e operações HTTP por entidade.
- `app/templates/` e `app/static/`: interface acessível com `data-testid` e `aria-invalid`.
- `data/seed/`: cooperados, UCs, rateios, operadoras, prestadores e referências de OS fictícios.
- `functional_tests/`: cenários CT001–CT012 documentados como comentários inline nos próprios testes Selenium Python: `functional_tests/unidades_consumidoras/test_rf02004_ct001_manutencao_uc.py`, `functional_tests/unidades_consumidoras/test_rf02004_ct002_validacao_inclusao_uc.py`, `functional_tests/unidades_consumidoras/test_rf02006_ct003_pesquisa_filtragem_rateios_uc.py`, `functional_tests/unidades_consumidoras/test_rf02008_ct004_atualizacao_status_uc.py`, `functional_tests/operadoras_energia/test_rf1_8_ct005_manutencao_operadora.py`, `functional_tests/operadoras_energia/test_rf1_8_ct006_validacao_cnpj_operadora.py`, `functional_tests/operadoras_energia/test_rf1_8_ct007_pesquisa_filtragem_operadora.py`, `functional_tests/operadoras_energia/test_rf1_8_ct008_inativacao_operadora.py`, `functional_tests/prestadores_servicos/test_rf02017_ct009_manutencao_prestador.py`, `functional_tests/prestadores_servicos/test_rf02017_ct010_validacao_cadastro_prestador.py`, `functional_tests/prestadores_servicos/test_rf02017_ct011_pesquisa_historico_prestador.py` e `functional_tests/prestadores_servicos/test_rf02017_ct012_auditoria_status_prestador.py`.
- `unit_tests/`: domínio, repositório JSON e integração das rotas.
- `docs/`: contrato, decisões locais, cobertura, rastreabilidade, plano e evidências TDD.

## Rotas principais

Cada módulo tem listagem, cadastro, detalhe, edição, alteração de status e exclusão lógica. Filtros são enviados por query string (`q`, `status` e, para UC, `cooperado_id`). A sessão permite escolher o usuário usado nos campos de auditoria.

## Limites didáticos

Autenticação é apenas um seletor local de usuário, não constitui controle de acesso. Cooperados, rateios e Ordens de Serviço são dados de referência; os módulos de origem não são implementados. Exclusão lógica é decisão didática local marcada com `decisao_local`. Questões em aberto dos cenários estão em `docs/decisoes_provisorias.md`. RF1.8 é mantido como rastreabilidade histórica dos cenários CT005–CT008.
