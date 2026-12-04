# Rastreabilidade

Autor: Jairo Costa da Cunha Junior.

| Requisito | Cenário | Teste Selenium | Teste unitário / integração |
|---|---|---|---|
| RF02004 cadastro e RF02005 consulta UC | CT001 | `functional_tests/unidades_consumidoras/test_rf02004_ct001_manutencao_uc.py` | `unit_tests/test_routes.py` |
| RF02004 validação UC | CT002 | `functional_tests/unidades_consumidoras/test_rf02004_ct002_validacao_inclusao_uc.py` | `unit_tests/test_unidades_consumidoras.py`, `unit_tests/test_routes.py` |
| RF02006 pesquisa/filtros e RF02007 rateios | CT003 | `functional_tests/unidades_consumidoras/test_rf02006_ct003_pesquisa_filtragem_rateios_uc.py` | `unit_tests/test_unidades_consumidoras.py` |
| RF02008 atualização e RF02009 status UC | CT004 | `functional_tests/unidades_consumidoras/test_rf02008_ct004_atualizacao_status_uc.py` | `unit_tests/test_unidades_consumidoras.py`, `unit_tests/test_routes.py` |
| RF1.8 — operadoras | CT005–CT008 | `functional_tests/operadoras_energia/test_rf1_8_ct005_manutencao_operadora.py`; `functional_tests/operadoras_energia/test_rf1_8_ct006_validacao_cnpj_operadora.py`; `functional_tests/operadoras_energia/test_rf1_8_ct007_pesquisa_filtragem_operadora.py`; `functional_tests/operadoras_energia/test_rf1_8_ct008_inativacao_operadora.py` | `unit_tests/test_operadoras_energia.py`, `unit_tests/test_routes.py` |
| RF02017 — prestadores | CT009–CT012 | `functional_tests/prestadores_servicos/test_rf02017_ct009_manutencao_prestador.py`; `functional_tests/prestadores_servicos/test_rf02017_ct010_validacao_cadastro_prestador.py`; `functional_tests/prestadores_servicos/test_rf02017_ct011_pesquisa_historico_prestador.py`; `functional_tests/prestadores_servicos/test_rf02017_ct012_auditoria_status_prestador.py` | `unit_tests/test_prestadores_servicos.py`, `unit_tests/test_routes.py` |
| Persistência JSON compartilhada | Todos os módulos | verificação de JSON em fluxos funcionais | `unit_tests/test_json_repository.py` |

RF1.8 é a identificação histórica dos cenários CT005–CT008. Os cenários completos estão nos comentários inline dos arquivos Selenium indicados. CT001 e CT009 marcam exclusão lógica com `decisao_local`, pois o requisito não define exclusão física.
