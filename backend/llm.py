from langchain.llms import Vertex
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain

llm = Vertex(model_name="gemini-pro")

prompt = PromptTemplate(
    input_variables=["context", "user_data"],
    template="""
You are an enterprise financial assistant.

Use ONLY the company benefits provided in context.
Return STRICT JSON ONLY.

Context:
{context}

User Data:
{user_data}

JSON FORMAT:
{{
  "priority": "High | Medium | Low",
  "action": "",
  "current": "",
  "recommended": "",
  "impact": "",
  "reasoning": ""
}}
"""
)

chain = LLMChain(llm=llm, prompt=prompt)
