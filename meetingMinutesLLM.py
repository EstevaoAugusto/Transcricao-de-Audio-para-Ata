# PARA MAIS DETALHES LEIA O README.md

import whisperx, ollama, gc, markdown
from weasyprint import HTML

device = "cpu"
model_size = "small"
compute_type = "int8"

def mmTranscription():
    try:
        # Carregando o Modelo
        model = whisperx.load_model(model_size, device, compute_type=compute_type, language="pt")

        # Entrada pelo nome do arquivo
        video_name = input("Digite o nome do vídeo: ")
        video_path = "./media/videos/" + video_name + ".mp4"
        audio = whisperx.load_audio(video_path)

        result = model.transcribe(audio, batch_size=2) # Transcrevendo o áudio

        # Passando a transcrição do modelo para .txt
        textPath = "./media/txt/" + video_name + ".txt"
        with open(textPath, "w", encoding="utf-8") as f: 
            for seg in result["segments"]:
                f.write(f"{seg['text']}\n")

        # Liberando RAM usada pelo modelo
        del model 
        gc.collect()

        with open(textPath, "r", encoding="utf-8") as f:
            brute_text = f.read()

        system_prompt = (
            "Você é um secretário executivo de alto nível. "
            "Vou te enviar uma transcrição de reunião com falas de oradores. "
            "Sua tarefa é criar uma Ata de Reunião profissional contendo: "
            "1. Assunto principal da reunião. "
            "2. Resumo dos tópicos discutidos. "
            "3. Decisões tomadas e próximos passos (To-do list)."
        )

        '''
            O que (talvez) adicionar no prompt:
            - Informações sobre o NIAD e membros Diretoria
            - Data
            - Local
            - Participantes
        '''

        response = ollama.chat(model="qwen3.5:4b", messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Aqui está a Ata da Reunião:\n\n{brute_text}"},
        ])

        mm_name = "ATA_" + video_name.upper() + ".md"
        mm_path = "./media/md/" + mm_name
        with open(mm_path, "w", encoding="utf-8") as f:
            f.write(response['message']['content'])
    
        print(f"Ata finalizada em {mm_name}!")

    except Exception as e:
        print(f"Erro: {e}")

def mdToPDFConverter():

    # Fazendo leitura do arquivo .md
    with open("./media/md/ATA_SERJAO.md", "r", encoding="utf-8") as f:
        md_file = f.read()

    brute_html = markdown.markdown(md_file) #Convertendo .md para HTML

    # Colocando um <style> básico no HTML 
    processed_html = f"""
    <style>
        body {{font-family: sans-serif; margin: 50px; line-height: 1.6}}
        h1 {{ color: #2c4e50; border-bottom: 2px solid #2c3e50; }}
    </style>
    <body>{brute_html}</body>
    """

    HTML(string=processed_html).write_pdf("./media/pdf/ATA_SERJAO.pdf") #Gerando o PDF


if __name__ == "__main__":
    #mmTranscription()
    mdToPDFConverter()
