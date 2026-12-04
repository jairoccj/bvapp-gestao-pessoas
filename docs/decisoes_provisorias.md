# Decisões provisórias e pendências

Autor: Jairo Costa da Cunha Junior. Escopo: CT001–CT012; RF02004–RF02009, RF1.8 e RF02017.

## Decisões locais

- **PROVISÓRIO – decisão didática local:** exclusão lógica para UC, operadoras e prestadores, com `excluido`, `excluido_em` e `excluido_por`; registros excluídos não aparecem na consulta padrão. Motivação: o requisito não define exclusão física. Testes correspondentes devem usar `@pytest.mark.decisao_local`.
- **PROVISÓRIO – decisão didática local:** usuário de sessão padrão `admin@bvapp.com.br`, selecionável pela tela inicial, empregado nos campos de autoria.
- **PROVISÓRIO – decisão didática local:** os cenários antigos chamam a família de operadoras de RF1.8; manter esse identificador e documentar o mapeamento, pois o documento BVApp também referencia outros requisitos para entidades relacionadas.
- **PROVISÓRIO – decisão didática local:** dados de cooperados, rateios e OS são fixtures fictícias locais, sem implementar os módulos de origem.

## Pendências

- Cenário CT001 pergunta se UC inativa deve aparecer em seletores de rateio; CT003 pergunta sobre escopo de visibilidade por perfil; CT008 pergunta sobre efeitos em cascata; CT011 pergunta sobre OS novas para prestador inativo. Nenhuma cascata, restrição ou autorização adicional será presumida.
