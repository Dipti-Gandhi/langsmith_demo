from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

prompt = ChatPromptTemplate.from_template(
    "Explain about the {topic}"
)

model = ChatOpenAI(
    model="gpt-4o-mini"
)

parser = StrOutputParser()

chain = prompt | model | parser

result = chain.invoke({
    "topic": "AI"
})


print(result)