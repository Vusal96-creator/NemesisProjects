import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from mentorLesson.langchainn.Langchainn import chain

# .env faylındakı API açarlarını sistemə tanıdırıq
load_dotenv()

# AI modelimizi (beynimizi) hazırlayırıq
model = ChatOpenAI(
    model="openai/gpt-oss-120b",
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
    temperature=0.1
)

prompt=ChatPromptTemplate.from_messages(
    [
        ("system","Sen bir turizm beledcisisen,  {olke} haqqinda melumat ver "),
        ("human","{sual}")
    ]
)

parser=StrOutputParser()

chain=prompt | model | parser

#invoke

# sual=chain.invoke({"olke":" Yaponiya ","sual":" Turizm yerləri haqqında məlumat ver "})
# print(sual)

#batch

# sual_listi=[
#     ({"olke":"Misir","sual":"Misir piramidaları və hotelləri haqqında məlumat ver"}),
#     ({"olke":"Fransa","sual":"Fransada yerləşən muzeylər haqqında məlumat ver"}),
#     ({"olke":"Uzbekistan","sual": "Tarixi abideleri haqqinda melumat ver" })
# ]

# sual=chain.batch(sual_listi)
# print(sual)

# suallar=chain.batch(sual_listi)
# for i in suallar:
#     print(i)

#stream

sual=chain.stream({"olke": "Italiya","sual":"Italiya haqqinda melumat ver"})

for chunk in sual:
    print(chunk, end="", flush=True)


