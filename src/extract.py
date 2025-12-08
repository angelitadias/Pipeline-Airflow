import os
import requests
import zipfile
import io

def extract_data(**kwargs):
    # Configuração de caminhos
    base_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'data', 'bronze'))
    os.makedirs(base_path, exist_ok=True)
    
    # URL oficial da Câmara dos Deputados (Ano 2023 - Dados consolidados)
    # Fonte: https://dadosabertos.camara.leg.br/
    url = "https://www.camara.leg.br/cotas/Ano-2023.csv.zip"
    file_path_zip = os.path.join(base_path, "Ano-2023.zip")
    file_path_csv = os.path.join(base_path, "Ano-2023.csv")

    print(f"Iniciando download de: {url}")
    
    # Download do arquivo
    response = requests.get(url, stream=True)
    if response.status_code == 200:
        with open(file_path_zip, 'wb') as f:
            f.write(response.content)
        print("Download concluído.")
        
        # Descompactação
        print("Descompactando arquivo...")
        with zipfile.ZipFile(file_path_zip, 'r') as zip_ref:
            zip_ref.extractall(base_path)
        
        print(f"Arquivo extraído em: {file_path_csv}")
        
        # Limpeza (opcional): remove o zip para economizar espaço
        os.remove(file_path_zip)
    else:
        raise Exception(f"Falha ao baixar arquivo. Status Code: {response.status_code}")

if __name__ == "__main__":
    extract_data()