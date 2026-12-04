# Contrato de interface e dados

Autor: Jairo Costa da Cunha Junior. Escopo: CT001–CT012; RF02004–RF02009, RF1.8 e RF02017.

Aplicação local Flask. Rotas de cada módulo: `/<modulo>` (lista), `/<modulo>/novo`, `/<modulo>/<id>`, `/<modulo>/<id>/editar`, `/<modulo>/<id>/status` e `/<modulo>/<id>/excluir`. Os nomes de módulo são `unidades-consumidoras`, `operadoras-energia` e `prestadores-servicos`. Formulários usam POST e cada campo usa `name` igual à chave JSON e `data-testid="campo-<chave>"`. Ações de gravação têm `data-testid="salvar"`; mensagens `data-testid="aviso-erro"`; registros `data-testid="registro-<id>"`; busca e status têm `data-testid="pesquisa"` e `data-testid="filtro-status"`.

Coleções JSON são listas de objetos em `unidades_consumidoras.json`, `operadoras_energia.json` e `prestadores_servicos.json`. Identificadores são strings. Data/hora ISO-8601 UTC. Auditoria usa `atualizado_em`, `atualizado_por`, `status_alterado_em`, `status_alterado_por`; exclusão provisória usa `excluido`, `excluido_em`, `excluido_por`. Seeds são fictícios e determinísticos. Campos obrigatórios e índices são os listados nos requisitos RF02004 e RF02017 e no contrato de cenários CT001–CT012.
