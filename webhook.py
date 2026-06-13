import pandas as pd
import time

def processar_monetizze(arquivo_csv="meus_produtos_monetizze.csv"):
    """
    Lê a planilha de produtos da Monetizze e envia para o Telegram.
    Certifique-se de que o CSV tenha as colunas: 
    Nome, Preco_Original, Preco_Atual, Desconto, Link_Afiliado, Imagem
    """
    try:
        print(f"📂 Lendo arquivo {arquivo_csv}...")
        df = pd.read_csv(arquivo_csv)
        
        # Limpeza básica: remove espaços extras nos nomes das colunas
        df.columns = df.columns.str.strip()
        
        for index, row in df.iterrows():
            print(f"📢 Processando: {row['Nome']}...")
            
            # Chama a função de envio original que você já possui
            sucesso = enviar_telegram(
                titulo=str(row['Nome']),
                preco_original=str(row['Preco_Original']),
                preco_atual=str(row['Preco_Atual']),
                desconto_porcentagem=int(row['Desconto']),
                link_afiliado=str(row['Link_Afiliado']),
                url_imagem=str(row['Imagem']),
                link_cupons_afiliado="", # Se não houver, deixe vazio
                avaliacao="4.8",
                vendas="1.000"
            )
            
            if sucesso:
                print("✅ Produto enviado!")
            else:
                print("❌ Falha no envio.")
            
            # Pausa para evitar bloqueio pelo Telegram
            time.sleep(3) 
            
    except FileNotFoundError:
        print(f"⚠️ Erro: O arquivo {arquivo_csv} não foi encontrado.")
    except Exception as e:
        print(f"⚠️ Erro inesperado ao processar Monetizze: {e}")

# Para rodar, basta chamar no seu bloco if __name__ == "__main__":
# processar_monetizze()
