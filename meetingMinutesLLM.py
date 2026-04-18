# PARA MAIS DETALHES LEIA O README.md

import whisperx, ollama, gc, markdown, datetime
from weasyprint import HTML #Futuramente será exportado para LaTeX

device = "cpu"
model_size = "medium"
compute_type = "int8"

date = datetime.datetime.now().strftime("%d/%m/%Y")

def mmTranscription():
    try:
        # Carregando o Modelo
        model = whisperx.load_model(model_size, device, compute_type=compute_type, language="pt")

        # Entrada pelo nome do arquivo
        video_name = input("Digite o nome do vídeo: ")
        video_path = "./media/videos/" + video_name + ".mp4"
        audio = whisperx.load_audio(video_path)

        result = model.transcribe(audio, batch_size=1) # Transcrevendo o áudio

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
            "Você é um secretário executivo de alto nível, responsável por transcrever os assuntos das reuniões em ATAS."
            "O você é secretário do núcleo de estudos NIAD (Núcleo de Estudos de Inteligência Artificial e Ciência de Dados) da UFLA (Universidade Federal de Lavras)."
            "Vou te enviar uma transcrição de reunião com falas de oradores. "
            f"A data de hoje é {date}."
            "Sua tarefa é criar uma Ata de Reunião profissional contendo: "
            "1. Assunto principal da reunião. "
            "2. Resumo dos tópicos discutidos. "
            "3. Decisões tomadas e próximos passos (To-do list)."
        )

        '''
        Prováveis adições no Prompt:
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

        return mm_path

    except Exception as e:
        print(f"Erro: {e}")

def mdToPDFConverter(path):

    # Fazendo leitura do arquivo .md
    with open(path, "r", encoding="utf-8") as f:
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
    mm_path = mmTranscription()
    mdToPDFConverter(mm_path)
