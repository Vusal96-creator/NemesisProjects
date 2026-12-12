# # ============================================================
# # Nümunə: İzləmənin aktiv olub-olmadığını yoxlamaq
# # ============================================================
#
# import os
# from dotenv import load_dotenv
# from langchain_openai import ChatOpenAI
#
# # .env faylındakı açarları mühit dəyişəninə yükləyirik
# load_dotenv()
#
# # Əgər .env faylında yazmamısansa, əl ilə də təyin edə bilərsən
# os.environ["LANGSMITH_TRACING"] = "true"
# os.environ["LANGSMITH_ENDPOINT"] = "https://api.smith.langchain.com"
# os.environ["LANGSMITH_PROJECT"] = "izleme_testi"
#
# # İzləmənin aktiv olub-olmadığını özümüz yoxlayaq
# izleme_aktivdir = os.environ.get("LANGSMITH_TRACING") == "true"
# print("İzləmə aktivdir?:", izleme_aktivdir)
# print("Layihə adı:", os.environ.get("LANGSMITH_PROJECT"))
#
# # Modeli yaradırıq
# model = ChatOpenAI(model="gpt-4o-mini")
#
# # Sadə bir sorğu göndəririk - bu zəng AVTOMATİK olaraq LangSmith-ə yazılacaq
# cavab = model.invoke("Salam! Sən kimsən, bir cümlə ilə təqdim et.")
#
# print("\nModelin cavabı:", cavab.content)

#measures

# ============================================================
# Nümunə: Bir zəngdən bütün ölçüləri (token, vaxt, qiymət, model) çıxarmaq
# ============================================================

# import os
# import time
# from dotenv import load_dotenv
# from langchain_openai import ChatOpenAI
# from langchain_community.callbacks.manager import get_openai_callback
#
# load_dotenv()
# os.environ["LANGSMITH_TRACING"] = "true"
# os.environ["LANGSMITH_PROJECT"] = "olculer_nomunesi"
#
# model = ChatOpenAI(model="gpt-4o-mini")
#
# sual = "Kosmosda səs niyə eşidilmir? Qısaca izah et."
#
# # get_openai_callback bloku daxilindəki zəngin xərcini toplayır
# with get_openai_callback() as xerc:
#     baslama = time.time()          # Zəngdən əvvəlki vaxtı yadda saxlayırıq
#     cavab = model.invoke(sual)     # Modelə sorğunu göndəririk
#     kecen_vaxt = time.time() - baslama   # Fərqi hesablayırıq
#
# # --- Bütün ölçüləri sıra ilə çap edirik ---
# print("Sual:", sual)
# print("Cavab:", cavab.content)
#
# print("\n--- ÖLÇÜLƏR ---")
# print("Model adı:", cavab.response_metadata["model_name"])
#
# token_melumati = cavab.response_metadata["token_usage"]
# print("Göndərilən token (prompt):", token_melumati["prompt_tokens"])
# print("Alınan token (completion):", token_melumati["completion_tokens"])
# print("Ümumi token:", token_melumati["total_tokens"])
#
# print("Gecikmə (latency):", round(kecen_vaxt, 2), "saniyə")
# print("Dollar xərci: $" + str(round(xerc.total_cost, 6)))
#
# # config parametri ilə qeydə tag və metadata əlavə edirik
# cavab = model.invoke(
#     " Menim maasim bu ay ne qeder olacaq ?",
#     config={
#         "tags": ["Vusal", "praktiki-mesgele"],
#         "metadata": {"istifadeci_id": "u_101", "dil": "az"}
#     }
#

# ============================================================
# Nümunə: İki alətli agent və onun run tree-si
# ============================================================

# import os
# from dotenv import load_dotenv
# from langchain_openai import ChatOpenAI
# from langchain_core.tools import tool
# from langgraph.prebuilt import create_react_agent
#
# load_dotenv()
# os.environ["LANGSMITH_TRACING"] = "true"
# os.environ["LANGSMITH_PROJECT"] = "agent_nomunesi"
#
# model = ChatOpenAI(model="gpt-4o-mini")
#
# # @tool dekoratoru adi Python funksiyasını "alətə" çevirir.
# # Docstring vacibdir - model bunu oxuyub alətin nə üçün olduğunu anlayır.
# @tool
# def kvadrat_hesabla(eded: int) -> int:
#     """Verilən ədədin kvadratını (özü ilə vurulmuş halını) hesablayır."""
#     return eded * eded
#
# @tool
# def cemi_tap(eded_1: int, eded_2: int) -> int:
#     """İki ədədi bir-birinə cəmləyir və nəticəni qaytarır."""
#     return eded_1 + eded_2
#
# # Agenti İKİ alətlə qururuq - model özü qərar verəcək hansını çağırsın
# agent = create_react_agent(model, tools=[kvadrat_hesabla, cemi_tap])
#
# # Sual belə qurulub ki, agent HƏR İKİ aləti çağırmalı olsun
# sual = "9-un kvadratı nə qədərdir? Sonra bu nəticəni 10 ilə cəmlə."
#
# # Agenti işə salırıq - "messages" LangGraph-ın standart giriş formatıdır
# netice = agent.invoke({"messages": [("user", sual)]})
#
# print("Sual:", sual)
# print("\nAgentin son cavabı:")
# print(netice["messages"][-1].content)
#
# # Agentin bütün mesaj tarixçəsini (addımlarını) da görə bilərik
# print("\n--- Agentin addımları (mesaj tarixçəsi) ---")
# for mesaj in netice["messages"]:
#     print("-", type(mesaj).__name__, "->", str(mesaj.content)[:80])

# import os
# from dotenv import load_dotenv
# from langchain_openai import ChatOpenAI
#
# # .env faylındakı açarları mühit dəyişəninə yükləyirik
# load_dotenv()
#
# # LangSmith izləməsini əl ilə də təyin edək (əgər .env-də yoxdursa)
# os.environ["LANGSMITH_TRACING"] = "true"
# os.environ["LANGSMITH_ENDPOINT"] = "https://api.smith.langchain.com"
# os.environ["LANGSMITH_PROJECT"] = "ilk_izleme"
#
# # Modeli yaradırıq
# model = ChatOpenAI(model="gpt-4o-mini")
#
# # Fərqli mövzularda 3 sual hazırlayırıq
# suallar = [
#     "Nyutonun hərəkət qanunlarından birincisini izah et.",
#     "Birinci Dünya Müharibəsi neçənci ildə başladı?",
#     "12-nin kvadrat kökü təxminən nə qədərdir?",
# ]
#
# # Hər sualı ayrı-ayrı modelə göndəririk
# for indeks, sual in enumerate(suallar, start=1):
#     cavab = model.invoke(sual)
#     print(f"\n--- Sual {indeks} ---")
#     print("Sual:", sual)
#     print("Cavab:", cavab.content)
#
# print("\nBitdi! smith.langchain.com -> 'ilk_izleme' layihəsinə bax.")


# import os
# from dotenv import load_dotenv
# from langchain_openai import ChatOpenAI
#
# load_dotenv()
# os.environ["LANGSMITH_TRACING"] = "true"
# os.environ["LANGSMITH_PROJECT"] = "token_izleme"
#
# model = ChatOpenAI(model="gpt-4o-mini")
#
# # İstifadəçidən sual alırıq
# istifadeci_sualı = input("Sualınızı yazın: ")
#
# # Modelə göndəririk
# cavab = model.invoke(istifadeci_sualı)
#
# # Token məlumatını cavabın metadata-sından çıxarırıq
# token_melumati = cavab.response_metadata["token_usage"]
#
# print("\n=== Cavab ===")
# print(cavab.content)
#
# print("\n=== Token Statistikası ===")
# print("Göndərilən (prompt) token:", token_melumati["prompt_tokens"])
# print("Alınan (completion) token:", token_melumati["completion_tokens"])
# print("Ümumi token:", token_melumati["total_tokens"])