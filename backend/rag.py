from langchain.vectorstores import Chroma
from langchain.embeddings import VertexAIEmbeddings
from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter

def build_vector_store():
    loader = PyPDFLoader("data/company_benefits.pdf")
    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=100
    )
    chunks = splitter.split_documents(documents)

    embeddings = VertexAIEmbeddings()
    vectordb = Chroma.from_documents(chunks, embeddings)

    return vectordb
