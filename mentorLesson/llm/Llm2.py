from openai import OpenAI
from dotenv import load_dotenv
import os

# from mentorLesson.llm.Llm import system_prompt
#
load_dotenv()  # .env faylını oxuyur
#
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
#
# # cavab=client.chat.completions.create(
# #     model="gpt-4o",
# #     temperature=0.1,
# #     messages=[
# #         {
# #             "role":"user",
# #             "content":" Bitcoinin gələcək 1 ildə dəyərini necə qiymətləndirə bilərsən ? "
# #         }
# #     ]
# # )
# #
# # print(cavab.choices[0].message.content)
# system_prompt="""
# Sən backend development mentorusan.
# Sadə dillə danış.
# Azərbaycan dilində cavab ver.
# """
# cavab=client.chat.completions.create(
#     model="gpt-4o",
#     messages=[
#         {
#             "role":"system",
#             "content":system_prompt
#         },
#         {
#             "role":"user",
#             "content":"API nədir ?"
#         }
#     ]
# )
#
# print(cavab.choices[0].message.content)
#
# cavab2=client.chat.completions.create(
#     model="gpt-4o",
#     messages=[
#         {
#             "role":"system",
#             "content":system_prompt
#         },
#         {
#             "role":"user",
#             "content":"Webhook nedir ?"
#         }
#     ]
# )
#
# print(cavab2.choices[0].message.content)

#
# from openai import OpenAI
# from dotenv import load_dotenv
# import os
#
# load_dotenv()
# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
#
# system_prompt = """
# Sən backend development mentorusan.
# Sadə dillə danış.
# Azərbaycan dilində cavab ver.
# """
#
# def ask(question: str) -> str:
#     response = client.chat.completions.create(
#         model="gpt-4o",
#         messages=[
#             {"role": "system", "content": system_prompt},
#             {"role": "user", "content": question},
#         ],
#     )
#     return response.choices[0].message.content
#
# print(ask("API nədir?"))
# print(ask("Webhook nədir?"))

#few_shot

# response=client.chat.completions.create(
#     model="gpt-4o",
#     messages=[
#         {
#             "role":"system",
#             "content":"Sentiment analizi et."
#         },
#         {
#             "role":"user",
#             "content":"""
#             Rəy:Məhsul çox yaxşıdır
#             Sentiment: Müsbət
#             """
#         },
#         {
#             "role":"user",
#             "content":"""
#             Rəy:Keyfiyyət çox pisdir
#             Sentiment: Mənfi
#             """
#         },
#         {
#             "role":"user",
#             "content":"""
#             Rəy: Sayt biraz yavaş idi
#             """
#         }
#     ]
# )
#
# print(response.choices[0].message.content)

#cot

cavab=client.chat.completions.create(
model="gpt-4o",
messages=[
    {
        "role":"system",
        "content":"""
        Sen hüququi müqavilələrə analiz edən botsan
Bunu siravi şəxslərin başa düşəcəyi şəkildə,sadə,izahlı,heçnəyi yaddan çıxarmadan yaz.
Addim addim bunlari et:
1.Müqavilələri analiz et
2.Userlərin suallarına əsasən en dolgun bendi tap
3.Cavabi sadelesdir ve usera teqdim et
4.Her hansı sual qalibmi onu sorus ve cavablar azerbaycan dilinde olsun.
        """
    },
{
        "role":"user",
        "content": "Magistrallarda maks sürət neçədir ?"
    }
]
)

print(cavab.choices[0].message.content)