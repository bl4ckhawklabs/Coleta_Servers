import csv
import os
import requests
import urllib3

# Desativa avisos de certificados SSL inválidos ou autoassinados
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


def consultar_servidor(alvo):
    alvo = alvo.strip()
    if not alvo or alvo.startswith("#"):
        return None

    dominio_limpo = alvo.replace("https://", "").replace("http://", "")
    protocolos = ["https://", "http://"]

    headers_requisicao = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) SecurityAudit/1.0"
    }

    for proto in protocolos:
        url = f"{proto}{dominio_limpo}"
        try:
            response = requests.head(
                url,
                headers=headers_requisicao,
                allow_redirects=True,
                timeout=6,
                verify=False,
            )

            server_header = response.headers.get(
                "Server", "Oculto / Não informado"
            )
            status_code = response.status_code

            print(f"[OK] {url} -> {server_header}")
            return [dominio_limpo, proto.replace("://", "").upper(), status_code, server_header]

        except requests.exceptions.RequestException:
            continue

    print(f"[ERRO] {dominio_limpo} -> Sem resposta")
    return [dominio_limpo, "N/A", "Erro de Conexão", "Sem resposta"]


def processar_arquivo(arquivo_entrada, arquivo_saida):
    if not os.path.exists(arquivo_entrada):
        print(f"Arquivo '{arquivo_entrada}' não encontrado.")
        return

    print(f"Lendo '{arquivo_entrada}' e salvando em '{arquivo_saida}'...\n")

    with open(arquivo_entrada, "r", encoding="utf-8") as f_in, open(
        arquivo_saida, "w", newline="", encoding="utf-8-sig"
    ) as f_out:
        escritor_csv = csv.writer(f_out, delimiter=";")

        # Cabeçalho da planilha
        escritor_csv.writerow(["Domínio / Subdomínio", "Protocolo", "Status HTTP", "Servidor / Versão"])

        for linha in f_in:
            resultado = consultar_servidor(linha)
            if resultado:
                escritor_csv.writerow(resultado)

    print(f"\nConcluído! Planilha salva em: {arquivo_saida}")


if __name__ == "__main__":
    processar_arquivo("sites.txt", "resultados_apache.csv")
