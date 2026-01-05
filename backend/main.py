from fastapi import FastAPI
from schema import FinancialInput
from rag import build_vector_store
from llm import chain

app = FastAPI(title="AI Financial Assistant")

vectordb = build_vector_store()

@app.post("/generate-plan")
def generate_plan(data: FinancialInput):
    docs = vectordb.similarity_search("401k benefits", k=3)
    context = "\n".join([d.page_content for d in docs])

    result = chain.run({
        "context": context,
        "user_data": data.dict()
    })

    return {"plan": result}
