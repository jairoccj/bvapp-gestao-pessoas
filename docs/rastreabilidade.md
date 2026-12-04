# Rastreabilidade

Autor: Jairo Costa da Cunha Junior.

| Requisito | Cenário | Teste Selenium | Teste unitário / integração |
|---|---|---|---|
| RF02004 cadastro e RF02005 consulta UC | CT001 | `functional_tests/unidades_consumidoras/test_rf02004_ct001_manutencao_uc.py` | `unit_tests/test_routes.py` |
| RF02004 validação UC | CT002 | `functional_tests/unidades_consumidoras/test_rf02004_ct002_validacao_inclusao_uc.py` | `unit_tests/test_unidades_consumidoras.py`, `unit_tests/test_routes.py` |
| RF02006 pesquisa/filtros e RF02007 rateios | CT003 | `functional_tests/unidades_consumidoras/test_rf02006_ct003_pesquisa_filtragem_rateios_uc.py` | `unit_tests/test_unidades_consumidoras.py` |
| RF02008 atualização e RF02009 status UC | CT004 | `functional_tests/unidades_consumidoras/test_rf02008_ct004_atualizacao_status_uc.py` | `unit_tests/test_unidades_consumidoras.py`, `unit_tests/test_routes.py` |
| RF1.8 — operadoras | CT005–CT008 | testes `test_rf1_8_ct005` a `test_rf1_8_ct008` em `functional_tests/operadoras_energia/` | `unit_tests/test_operadoras_energia.py`, `unit_tests/test_routes.py` |
| RF02017 — prestadores | CT009–CT012 | testes `test_rf02017_ct009` a `test_rf02017_ct012` em `functional_tests/prestadores_servicos/` | `unit_tests/test_prestadores_servicos.py`, `unit_tests/test_routes.py` |
| Persistência JSON compartilhada | Todos os módulos | verificação de JSON em fluxos funcionais | `unit_tests/test_json_repository.py` |

RF1.8 é a identificação histórica dos cenários CT005–CT008; os dados e requisitos citados nos cenários antigos foram mantidos. CT001, CT005 e CT009 marcam exclusão lógica com `decisao_local`, pois o requisito não define exclusão física.
