from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()

model=ChatOpenAI(
    model="openai/gpt-oss-120b",
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
    temperature=0.9,
)

prompt=ChatPromptTemplate.from_messages(
    [
        ("system","Sen bir turizm beledcisisen,  {olke} haqqinda melumat ver "),
        ( "human", " {sual} ")
    ]
)

parser=StrOutputParser()

chain=prompt | model | parser

sual1=chain.invoke({"olke":"Italiya","sual":"Italiya metbexi haqqinda melumat ver"})

print(sual1)

#Task0

# prompt=ChatPromptTemplate.from_messages(
# [
#         ("system","Sən elektronika mağazasının müştəri dəstəyi mütəxəssisisən. "
#      "Müştərinin şikayətini diqqətlə oxu, empatiya göstər, üzr istə "
#      "və konkret həll təklif et." ),
#         ("human","{şikayət}")
#     ]
# )
#
# parser=StrOutputParser()
#
# chain=prompt | model | parser
#
# sual=chain.invoke({
# "şikayət": "Sifariş verdiyim qulaqcıq 2 gün işlədikdən sonra sınıq çıxdı!"
# })
#
# print(sual)

#task1
# parser=StrOutputParser()
#
# prompt=ChatPromptTemplate.from_messages(
#     [
#         ("system","Sən film eksperti kimi fəaliyyət göstərirsən. "
#      "İstifadəçinin əhvalına uyğun 3 film tövsiyə et və hər biri üçün qısa səbəb yaz."),
#         ("human","Əhvalım: {ehval}")
#     ]
# )
#
#
#
# chain=prompt | model | parser
#
# sual=chain.invoke({
# "ehval":"Bu gün çox stresliyem."
# })
#
# print(sual)

