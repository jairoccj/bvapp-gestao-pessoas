# Cobertura por cenário

Autor: Jairo Costa da Cunha Junior. Execução mais recente após refatoração: **34 testes aprovados**, sendo 12 Selenium e 22 de domínio, repositório e rotas. A cobertura abaixo é por cenário; não representa cobertura percentual de linhas.

| CT | Requisitos | Teste funcional | Evidência de domínio/rota | Estado |
|---|---|---|---|---|
| CT001 | RF02004–RF02005 | `functional_tests/unidades_consumidoras/test_rf02004_ct001_manutencao_uc.py` | `test_routes.py` — cadastro e exclusão lógica | Verde; exclusão provisória |
| CT002 | RF02004 | `functional_tests/unidades_consumidoras/test_rf02004_ct002_validacao_inclusao_uc.py` | `test_unidades_consumidoras.py`, `test_routes.py` | Verde |
| CT003 | RF02006–RF02007 | `functional_tests/unidades_consumidoras/test_rf02006_ct003_pesquisa_filtragem_rateios_uc.py` | `test_unidades_consumidoras.py` | Verde |
| CT004 | RF02008–RF02009 | `functional_tests/unidades_consumidoras/test_rf02008_ct004_atualizacao_status_uc.py` | `test_unidades_consumidoras.py`, `test_routes.py` | Verde |
| CT005 | RF1.8 | `functional_tests/operadoras_energia/test_rf1_8_ct005_manutencao_operadora.py` | persistência JSON | Verde |
| CT006 | RF1.8 | `functional_tests/operadoras_energia/test_rf1_8_ct006_validacao_cnpj_operadora.py` | `test_operadoras_energia.py`, `test_routes.py` | Verde |
| CT007 | RF1.8 | `functional_tests/operadoras_energia/test_rf1_8_ct007_pesquisa_filtragem_operadora.py` | `test_operadoras_energia.py` | Verde |
| CT008 | RF1.8 | `functional_tests/operadoras_energia/test_rf1_8_ct008_inativacao_operadora.py` | `test_operadoras_energia.py` | Verde |
| CT009 | RF02017 | `functional_tests/prestadores_servicos/test_rf02017_ct009_manutencao_prestador.py` | persistência JSON | Verde; exclusão provisória |
| CT010 | RF02017 | `functional_tests/prestadores_servicos/test_rf02017_ct010_validacao_cadastro_prestador.py` | `test_prestadores_servicos.py`, `test_routes.py` | Verde |
| CT011 | RF02017 | `functional_tests/prestadores_servicos/test_rf02017_ct011_pesquisa_historico_prestador.py` | `test_prestadores_servicos.py`, `test_routes.py` | Verde |
| CT012 | RF02017 | `functional_tests/prestadores_servicos/test_rf02017_ct012_auditoria_status_prestador.py` | `test_prestadores_servicos.py` | Verde |

A suíte final está em `docs/evidencias_tdd/99-suite-final-green.txt`. Os testes cobrem os fluxos definidos e suas principais regras; não há medição de branch coverage.
