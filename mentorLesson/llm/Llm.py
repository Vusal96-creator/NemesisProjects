from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()  # .env faylını oxuyur

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
#1st

cavab=client.chat.completions.create(
        model="gpt-4o",
        max_tokens=600,
        messages=[
        {
            "role":"user",
            "content":"Pyhton nedir?"
        }
    ]
)
#
print(cavab.choices[0].message.content)

#system_prompt

# system_prompt="""
#                 Sən backend development mentorusan.
#                 Sadə dillə danış.
#                 Azərbaycan dilində cavab ver.
#             """
# cavab=client.chat.completions.create(
#     model="gpt-4o",
#     max_tokens=600,
#     messages=[
#         {
#             "role":"system",
#             "content": system_prompt
#         },
#         {
# "role":"user",
# "content":"API nədir?"
#         }
#     ]
# )
# print(cavab.choices[0].message.content)

#temperature

# response=client.chat.completions.create(
# model="gpt-4.1-mini",
# temperature=0.8,
# max_tokens=100,
# messages=[
#         {
# "role":"user",
# "content":"Goygol haqqinda seir yaz"
#         }
#     ]
# )
#
# print(response.choices[0].message.content)


#few_shot

# response=client.chat.completions.create(
# model="gpt-4.1-mini",
# messages=[
#
#         {
# "role":"system",
# "content":"Sentiment analizi et."
#         },
#
#         {
# "role":"user",
# "content":"""
#             Rəy: Məhsul çox yaxşıdır
#             Sentiment: Müsbət
#             """
#         },
#
#         {
# "role":"user",
# "content":"""
#             Rəy: Keyfiyyət çox pisdir
#             Sentiment: Mənfi
#             """
#         },
#
#         {
# "role":"user",
# "content":"""
#             Rəy: Sayt biraz yavaş idi
#             """
#         }
#     ]
# )
#
# print(response.choices[0].message.content)

# cavab=client.chat.completions.create(
# model="gpt-4o",
# messages=[
#         {
# "role":"system",
# "content":"""
# Sen hüququi müqavilələrə analiz edən botsan
# Bunu siravi şəxslərin başa düşəcəyi şəkildə,sadə,izahlı,heçnəyi yaddan çıxarmadan yaz.
# Addim addim bunlari et:
# 1.Müqavilələri analiz et
# 2.Userlərin suallarına əsasən en dolgun bendi tap
# 3.Cavabi sadelesdir ve usera teqdim et
# 4.Her hansı sual qalibmi onu sorus ve cavablar azerbaycan dilinde olsun.
# """},
#     {
#         "role":"user",
#         "content": "Inzibati Xetalar Mecellesi haqqinda addimlar ile tap getir"
#     }
#     ]
# )
#
# print(cavab.choices[0].message.content)




