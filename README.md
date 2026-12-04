# Verificador de Versão do Servidor Web (Apache)
![Python](https://img.shields.io/badge/Python-3.6%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Apache](https://img.shields.io/badge/Apache-HTTP_Server-D22128?style=for-the-badge&logo=apache&logoColor=white)
![Requests](https://img.shields.io/badge/Library-Requests-3776AB?style=for-the-badge)
![Cybersecurity](https://img.shields.io/badge/Cybersecurity-Security-000000?style=for-the-badge&logo=hackthebox&logoColor=white)
![HTTP](https://img.shields.io/badge/Protocol-HTTP%2FHTTPS-005571?style=for-the-badge)
![OSINT](https://img.shields.io/badge/OSINT-Reconnaissance-FF6600?style=for-the-badge)
![CSV](https://img.shields.io/badge/Export-CSV-217346?style=for-the-badge&logo=microsoftexcel&logoColor=white)
![Automation](https://img.shields.io/badge/Automation-Network-6A0DAD?style=for-the-badge)
![Platform](https://img.shields.io/badge/Platform-Multiplatform-0078D6?style=for-the-badge)
![Ethical Use](https://img.shields.io/badge/Usage-Authorized_Only-red?style=for-the-badge)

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
