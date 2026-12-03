from dotenv import load_dotenv
from langchain_ollama import OllamaEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore
from load import load_pdf
from split import split_text

load_dotenv()


def build_vector_store(chunks):

    embeddings = OllamaEmbeddings(model="nomic-embed-text")

    vector_store = InMemoryVectorStore.from_texts(
        texts=[chunk.page_content for chunk in chunks],
        embedding=embeddings,
    )

    return vector_store


if __name__ == "__main__":

    text = load_pdf(
        "sample.pdf/DSA_Midterm_Reexam_Cpp14_Code_Pack.pdf"
    )

    chunks = split_text(text)

    vector_store = build_vector_store(chunks)

    print("Vector store created successfully!")

    print("Total chunks:", len(chunks))