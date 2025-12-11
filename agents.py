from dotenv.main import load_dotenv
import os
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()
key=os.getenv("HF_TOKEN")
llm=ChatOpenAI(
    model="ServiceNow-AI/Apriel-1.6-15b-Thinker:together",
    api_key=key,
    base_url="https://router.huggingface.co/v1"
)

research_agent_prompt="you are a market researcher. find latest content trends for:{topic}"
def research_agent(topic):
    return llm.invoke(research_agent_prompt.format(topic=topic)).content

format_prompt="you are a content strategist.convert this research into post ideas:{data}"
def formatter_agent(data):
    return llm.invoke(format_prompt.format(data=data)).content


