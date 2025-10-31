from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv
load_dotenv()
model=HuggingFaceEmbeddings(model="sentence-transformers/all-MiniLM-L6-v2")
res=model.embed_query("the capital of india is new delhi")
print(str(res))