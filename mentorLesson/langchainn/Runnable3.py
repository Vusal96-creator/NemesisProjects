import os
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import (
    RunnableParallel,
    RunnableLambda,
    RunnablePassthrough,
)
from langchain_core.runnables.history import RunnableWithMessageHistory

#passthrough

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.runnables import RunnablePassthrough
from dotenv import load_dotenv
import os

load_dotenv()

model = ChatOpenAI(
    model="openai/gpt-oss-120b",
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)
parser = StrOutputParser()

duygu_prompt = ChatPromptTemplate.from_messages([
    ("system", "Verilən müştəri rəyinin əhval-ruhiyyəsini tək sözlə bildir: Pozitiv, Neqativ və ya Qarışıq."),
    ("human", "{rəy}")
])
duygu_chain = duygu_prompt | model | parser

tam_zəncir = RunnablePassthrough.assign(
    əhval=duygu_chain
)

nəticə = tam_zəncir.invoke({"rəy": "Məhsul çox gec çatdı, amma keyfiyyəti yaxşı idi"})
print(nəticə)
# Çıxış: {'rəy': '...', 'əhval': 'Qarışıq'}


#paralel

from langchain_core.runnables import RunnableParallel

parser = StrOutputParser()

analiz_prompt = ChatPromptTemplate.from_messages([
    ("system", "Vakansiyanın çətinlik dərəcəsini müəyyən et (Asan/Orta/Çətin)."),
    ("human", "{text}")
])
analiz_chain = analiz_prompt | model | parser

letter_prompt = ChatPromptTemplate.from_messages([
    ("system", "Bu vakansiya üçün 1 cümləlik maraqlı müraciət mətni yaz."),
    ("human", "{text}")
])
letter_chain = letter_prompt | model | parser

parallel_analysis = RunnableParallel(
    derece = analiz_chain,
    muraciet = letter_chain
)

result = parallel_analysis.invoke({"text": "AI Engineer, Bakı, 3000+ AZN maaş."})
print(result)
# Çıxış: {'derece': '...', 'muraciet': '...'}

##runnablelambda

def boyutmek(data):
    boyudulmus_derece = data['derece'].upper()

    return {
        "derece": boyudulmus_derece,
        "muraciet": data['muraciet']
    }

yeni_zencir = parallel_analysis | RunnableLambda(boyutmek)
cavab = yeni_zencir.invoke({"text": "AI vakansiyasi, 3000 azn maas, nahar+servis daxildir"})
print(cavab)
# Çıxış: {'derece': 'ORTA', 'muraciet': '...'}


#message

from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.chat_history import InMemoryChatMessageHistory

# Sadə yaddaş anbarı
user_memories = {}

def get_user_history(session_id: str):
    if session_id not in user_memories:
        user_memories[session_id] = InMemoryChatMessageHistory()
    return user_memories[session_id]

# Tarixçəni dəstəkləyən Prompt
history_prompt = ChatPromptTemplate.from_messages([
    ("system", "Sən yaddaşı olan karyera məsləhətçisisən."),
    ("placeholder", "{history}"), # Köhnə söhbətlər bura dolacaq
    ("human", "{user_input}")
])

# Yaddaşlı zənciri aktivləşdiririk
brain_chain = history_prompt | model | parser

final_smart_assistant = RunnableWithMessageHistory(
    brain_chain,
    get_user_history,
    input_messages_key="user_input",
    history_messages_key="history"
)

# Sınaq
config = {"configurable": {"session_id": "murad_001"}}

# 1. Sual
print(final_smart_assistant.invoke({"user_input": "Salam, mən Murad. Python bilirəm."}, config=config))

# 2. Sual (Yaddaşı yoxlayırıq)
print(final_smart_assistant.invoke({"user_input": "Mənim adım nə idi və nə bilirdim?"}, config=config))