import os
import tempfile

import streamlit as st
import numpy as np
import faiss

from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
from openai import OpenAI


#configuracao

client = OpenAI(
    api_key="SUA_API_KEY"
)

modelo_embedding = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

st.set_page_config(
    page_title="Assistente de Documentos IA",
    layout="wide"
)

st.title("📄 Assistente Inteligente de Documentos")

arquivo = st.file_uploader(
    "Escolha um PDF",
    type="pdf"
)

#funcoes

def extrair_texto(pdf):

    leitor = PdfReader(pdf)

    texto = ""

    for pagina in leitor.pages:

        conteudo = pagina.extract_text()

        if conteudo:
            texto += conteudo

    return texto


def dividir_texto(texto, tamanho=1000):

    partes = []

    for i in range(0, len(texto), tamanho):

        partes.append(texto[i:i+tamanho])

    return partes


def criar_indice(chunks):

    embeddings = modelo_embedding.encode(chunks)

    embeddings = np.array(embeddings).astype("float32")

    indice = faiss.IndexFlatL2(embeddings.shape[1])

    indice.add(embeddings)

    return indice, embeddings


def buscar_contexto(pergunta, indice, chunks):

    vetor = modelo_embedding.encode([pergunta])

    vetor = np.array(vetor).astype("float32")

    _, ids = indice.search(vetor, 3)

    contexto = ""

    for i in ids[0]:

        contexto += chunks[i] + "\n"

    return contexto


def responder(pergunta, contexto):

    resposta = client.chat.completions.create(

        model="gpt-4.1-mini",

        messages=[

            {
                "role":"system",
                "content":"Responda apenas utilizando o contexto fornecido."
            },

            {
                "role":"user",
                "content":f"""
Contexto:

{contexto}

Pergunta:

{pergunta}
"""
            }

        ]

    )

    return resposta.choices[0].message.content


#execucao

if arquivo:

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp:

        temp.write(arquivo.read())

        caminho = temp.name

    texto = extrair_texto(caminho)

    chunks = dividir_texto(texto)

    indice, embeddings = criar_indice(chunks)

    pergunta = st.text_input("Faça uma pergunta")

    if pergunta:

        contexto = buscar_contexto(
            pergunta,
            indice,
            chunks
        )

        resposta = responder(
            pergunta,
            contexto
        )

        st.subheader("Resposta")

        st.write(resposta)

