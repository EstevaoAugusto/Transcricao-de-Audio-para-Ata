# 🎙️ Transcrição de Áudio para Ata

Este projeto automatiza a criação de atas de reunião a partir de vídeos, utilizando IA para transcrição e processamento de texto. **Status: Em fase inicial / Esboço.**

## 🛠️ Tecnologias Utilizadas
* [WhisperX](https://github.com/m-bain/whisperX) (Transcrição rápida com alinhamento)
* [Ollama](https://ollama.com/) (LLM local para sumarização da ata)
* [Markdown](https://pypi.org/project/Markdown/) (Conversão de texto)
* [WeasyPrint](https://weasyprint.org/) (Geração de PDF profissional)

## 📋 Pré-requisitos
Além do Python, certifique-se de ter o **Ollama** instalado e rodando na sua máquina, as dependências de sistema do WeasyPrint (como o Pango), e as dependências do WhisperX (como FFmpeg).

```bash 
pip install whisperx markdown weasyprint
```

## 📋 Instalação

1. Clone o repositório:

```bash 
git clone [https://github.com/EstevaoAugusto/Transcricao-de-Audio-para-Ata](https://github.com/EstevaoAugusto/Transcricao-de-Audio-para-Ata)
```

2. Crie e ative seu ambiente virtual:

```bash
python -m venv mm-env
source mm-env/bin/activate  # No Windows use: mm-env\Scripts\activate
```

3. Instale as dependências:

```bash 
pip install -r requirements.txt
```

## 📁 Estrutura de Pastas

O script meetingMinutesLLM.py espera a seguinte estrutura de diretórios:

    Vídeos: ./media/videos/

    Markdown: ./media/md/

    Texto bruto: ./media/txt/

    PDF final: ./media/pdf/

## 🚀 Como Usar

    Coloque seu arquivo de vídeo (formato .mp4) em ./media/videos/.

    Execute o script: python meetingMinutesLLM.py.

    Digite o nome do arquivo quando solicitado (sem a extensão .mp4).

    O PDF da ata será gerado automaticamente em ./media/pdf/.

## ⚙️ Configurações (Ajuste de Performance)

No script principal, você pode ajustar as seguintes variáveis de acordo com seu setup:

    Device: Alterar de "cpu" para "cuda" caso possua GPU NVIDIA.

    Modelo WhisperX: O padrão é "small" para agilidade, mas pode ser alterado para "large-v3" para maior precisão.