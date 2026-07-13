# Assistente de Documentos com IA

## Sobre o projeto

Este projeto consiste em um assistente inteligente capaz de responder perguntas com base no conteúdo de documentos PDF enviados pelo usuário.

O sistema realiza a extração do texto, cria embeddings, indexa as informações utilizando FAISS e utiliza um modelo de linguagem para gerar respostas baseadas exclusivamente no conteúdo do documento.

## Tecnologias utilizadas

- Python
- Streamlit
- OpenAI API
- FAISS
- Sentence Transformers
- PyPDF

## Funcionalidades

- Upload de arquivos PDF
- Extração automática do texto
- Divisão do conteúdo em blocos
- Geração de embeddings
- Indexação utilizando FAISS
- Busca semântica
- Respostas baseadas no documento enviado

## Estrutura do projeto

```
assistente-documentos-ia/
│
├── documentos/
│
├── app.py
├── requirements.txt
└── README.md
```

## Como executar

1. Clone este repositório.

2. Instale as dependências:

```bash
pip install -r requirements.txt
```

3. Configure sua chave da OpenAI no arquivo `app.py`.

4. Execute a aplicação:

```bash
streamlit run app.py
```

## Como utilizar

- Faça o upload de um arquivo PDF.
- Aguarde o processamento do documento.
- Digite uma pergunta relacionada ao conteúdo.
- O sistema retornará uma resposta baseada nas informações encontradas no documento.

## Autor

Pablo V. Lara
