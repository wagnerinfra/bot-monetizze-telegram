import pandas as pd

def processar_monetizze():
    # 1. Carrega sua planilha de produtos da Monetizze
    df = pd.read_csv("meus_produtos_monetizze.csv")
    
    for index, row in df.iterrows():
        # 2. Usa a mesma função de envio que você já tem no seu bot
        enviar_telegram(
            titulo=row['Nome'],
            preco_original=row['Preco_Original'],
            preco_atual=row['Preco_Atual'],
            desconto_porcentagem=row['Desconto'],
            link_afiliado=row['Link_Afiliado'],
            url_imagem=row['Imagem']
        )
        time.sleep(2) # Pausa entre envios