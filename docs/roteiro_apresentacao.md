# Roteiro de apresentação (5–8 minutos)

Autor: Jairo Costa da Cunha Junior.

1. Apresentar arquitetura Flask, domínio puro, repositório JSON atômico e execução local.
2. Demonstrar UC: cadastro, filtros combinados, rateios vinculados e auditoria.
3. Demonstrar operadora e prestador: unicidade CNPJ, pesquisa, status, histórico OS e auditoria.
4. Mostrar execução de pytest, evidências reais e histórico dos commits TDD.
5. Explicar decisões provisórias e pendências sem atribuí-las ao requisito oficial.

Os cenários completos CT001–CT012, incluindo passos, alternativas, exceções, regras e dados esperados, estão inline em `functional_tests/unidades_consumidoras/test_rf02004_ct001_manutencao_uc.py`, `functional_tests/unidades_consumidoras/test_rf02004_ct002_validacao_inclusao_uc.py`, `functional_tests/unidades_consumidoras/test_rf02006_ct003_pesquisa_filtragem_rateios_uc.py`, `functional_tests/unidades_consumidoras/test_rf02008_ct004_atualizacao_status_uc.py`, `functional_tests/operadoras_energia/test_rf1_8_ct005_manutencao_operadora.py`, `functional_tests/operadoras_energia/test_rf1_8_ct006_validacao_cnpj_operadora.py`, `functional_tests/operadoras_energia/test_rf1_8_ct007_pesquisa_filtragem_operadora.py`, `functional_tests/operadoras_energia/test_rf1_8_ct008_inativacao_operadora.py`, `functional_tests/prestadores_servicos/test_rf02017_ct009_manutencao_prestador.py`, `functional_tests/prestadores_servicos/test_rf02017_ct010_validacao_cadastro_prestador.py`, `functional_tests/prestadores_servicos/test_rf02017_ct011_pesquisa_historico_prestador.py` e `functional_tests/prestadores_servicos/test_rf02017_ct012_auditoria_status_prestador.py`.
