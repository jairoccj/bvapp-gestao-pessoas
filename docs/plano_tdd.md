# Plano e registro TDD

Autor: Jairo Costa da Cunha Junior.

| Ciclo | Evidência RED | Evidência GREEN | Commit(s) |
|---|---|---|---|
| BASE e DOCS | — | estrutura, cenários preservados, contrato e documentação | `11577d1`, `425533e`, `ec1ff31`, `bf160b2`, `2ec74cf`, `15836ea` |
| JsonRepository | `01-json-repository-red.txt` (3 falhas comportamentais, 1 aprovado) | `02-json-repository-green.txt` (4 aprovados) | `afb9130`, `fb5489c` |
| Domínios | `03-domain-red.txt` (8 falhas por regras ausentes) | `04-domain-green.txt` (12 aprovados junto ao repositório) | `ada5b9a`, `143b827` |
| Interface e rotas | Não houve commit RED funcional prévio. Os testes Selenium e de rotas foram adicionados depois da implementação inicial e usados para encontrar/corrigir erros. | `05-suite-green.txt` (34 aprovados) | `1ea00a1` |
| REFACTOR de rotas | — | `06-suite-refactor-green.txt` (34 aprovados) | `0749961` |
| REFACTOR Selenium | `07-suite-refactor-attempt.txt` e `08-suite-refactor-attempt.txt` (falhas transitórias de espera/navegação; não são evidências RED) | `09-suite-refactor-green.txt` (34 aprovados) | `2af7d65` |
| DOCS final | — | `99-suite-final-green.txt` | commit final desta documentação |

Na consolidação final, os cenários CT001–CT012 passaram a estar integralmente comentados nos métodos Selenium correspondentes em `functional_tests/`; os arquivos separados em Markdown foram removidos.

O histórico registra os ciclos realmente executados. A fase de interface não seguiu a ordem RED antes da implementação; as evidências não são apresentadas como se tivessem seguido. Não houve `amend`, rebase, squash ou push.
