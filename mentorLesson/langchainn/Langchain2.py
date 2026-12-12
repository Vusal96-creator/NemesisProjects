# from langchain_core.output_parsers import StrOutputParser
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_openai import ChatOpenAI
# from dotenv import load_dotenv
# import os
#
# load_dotenv()
#
# model = ChatOpenAI(
#     model="openai/gpt-oss-120b",
#     api_key=os.getenv("GROQ_API_KEY"),
#     base_url="https://api.groq.com/openai/v1"
# )
#
#
# prompt=ChatPromptTemplate.from_messages(
#     [
#         ("system","Sən peşəkar səyahət bələdçisisən. {ölkə} haqqında qısa və maraqlı məlumat ver."),
#         ("human","{sual}")
#     ]
# )
#
# parser=StrOutputParser()
#
# chain = prompt | model | parser
#
# sual1=chain.invoke({"ölkə":"Italiya","sual":" Mətbəx haqqında məluamt ver "})
#
# print(sual1)



from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()

model = ChatOpenAI(
    model="openai/gpt-oss-120b",
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
    temperature=0.7
)
#invoke

# parser = StrOutputParser()
#
# prompt = ChatPromptTemplate.from_messages([
#     ("system",
#      "Sən film eksperti kimi fəaliyyət göstərirsən. "
#      "İstifadəçinin əhvalına uyğun 3 film tövsiyə et və hər biri üçün qısa səbəb yaz."),
#     ("human", "Əhvalım: {ehval}")
# ])
#
# chain = prompt | model | parser


# result = chain.invoke({
#     "ehval": "Bu gün çox patriotam "
# })
#
# print(result)

#batch
# Şablonumuzu qururuq

travel_template = ChatPromptTemplate.from_messages([
    ("system", "Sən peşəkar səyahət bələdçisisən. {ölkə} haqqında qısa və maraqlı məlumat ver."),
    ("human", "{sual}")
])

parser = StrOutputParser()

chain=travel_template | model | parser

#batch

# sual_siyahisi = [
#     {"ölkə": "Fransa", "sual": "Eyfel qülləsi neçə metrdir?"},
#     {"ölkə": "Yaponiya", "sual": "Samuraylar kimlərdir?"},
#     {"ölkə": "Misir", "sual": "Piramidaları kim tikib?"}
# ]
#
# coxlu_cavablar=chain.batch(sual_siyahisi)
#
# # print(coxlu_cavablar)
# for cavab in coxlu_cavablar:
#     print(f"Cavab: {cavab}")

#stream



sual=chain.stream({"ölkə": "Italiya","sual":"Italiya haqqinda melumat ver"})

for chunk in sual:
    print(chunk, end="", flush=True)

# print(sual)




















