# Coleta_Servers
# Verificador de Versão do Servidor Web (Apache)

Script em Python desenvolvido para automatizar a coleta do cabeçalho HTTP `Server` em uma lista de domínios e subdomínios, exportando os resultados diretamente para uma planilha CSV.

## Funcionalidades

* **Leitura em lote:** Processa múltiplos domínios e subdomínios a partir de um arquivo `.txt`.
* **Prioridade HTTPS:** Tenta estabelecer conexão via `HTTPS` primeiro e realiza fallback automático para `HTTP` caso o site não suporte SSL/TLS.
* **Tolerância a certificados:** Ignora erros de certificados SSL autoassinados ou expirados para garantir a leitura do cabeçalho em ambientes de homologação.
* **Exportação para CSV:** Gera automaticamente o arquivo `resultados_apache.csv` formatado com separador `;` e codificação `UTF-8-SIG` (compatível com Microsoft Excel e Google Sheets).

## Pré-requisitos

* **Python 3.6+** instalado na máquina.
* Biblioteca `requests` instalada.

Para instalar a dependência necessária, execute:

```bash
pip install requests
```

## Estrutura de Arquivos

Certifique-se de manter os arquivos na mesma pasta:

```text
projeto/
├── verificar_lista.py      # Script principal
├── sites.txt               # Arquivo de entrada com os domínios
└── resultados_apache.csv   # Arquivo de saída gerado após a execução
```

## Como Usar

1. Crie ou edite o arquivo **`sites.txt`** inserindo um domínio ou subdomínio por linha (não é necessário incluir `http://` ou `https://`, mas o script trata caso existam). Linhas vazias ou iniciadas com `#` são ignoradas.

   **Exemplo de `sites.txt`:**
   ```text
   exemplo.com.br
   ://exemplo.com.br
   ://exemplo.com
   # Comentário ignorado
   ```

2. Execute o script pelo terminal:

   ```bash
   python verificar_lista.py
   ```

3. Ao finalizar, abra o arquivo **`resultados_apache.csv`** gerado no diretório.

## Exemplo de Saída (`resultados_apache.csv`)

| Domínio / Subdomínio | Protocolo | Status HTTP | Servidor / Versão |
| :--- | :--- | :--- | :--- |
| `exemplo.com.br` | HTTPS | 200 | Apache/2.4.58 (Ubuntu) |
| `://exemplo.com.br` | HTTPS | 200 | Apache |
| `://exemplo.com` | HTTP | 301 | Oculto / Não informado |
| `://exemplo.com` | N/A | Erro de Conexão | Sem resposta |

## Observações

* **Cabeçalho genérico (`Apache` sem versão):** Quando o retorno exibe apenas `Apache`, o servidor está configurado com práticas de *hardening* (como `ServerTokens Prod`) ou protegido por um proxy reverso/WAF que oculta a versão exata.
* **Uso ético:** Utilize esta ferramenta apenas em domínios e infraestruturas onde você possui autorização para realizar levantamentos e auditorias.
