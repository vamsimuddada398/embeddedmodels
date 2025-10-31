from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()
llm=ChatOpenAI(model='GPT-4o',temperature=0.5, max_completion_tokens=40)
result=llm.invoke("what is the capital of india")
print(result)
