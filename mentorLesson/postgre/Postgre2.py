import psycopg2   # körpü kitabxanamızı çağırırıq

# connect() — Postgres-ə bağlantı yaradır
# Buradakı 5 məlumat DataGrip-də doldurduğumuz eyni 5 xanadır
conn = psycopg2.connect(
    host="localhost",        # database harada yerləşir: öz kompüterimizdə
    port=5432,               # Postgres-in qapı nömrəsi
    database="ai_course3",    # DataGrip-də yaratdığımız database
    user="postgres",         # istifadəçi adı
    password="Vusal9696="   # sizin şifrəniz
)

print("Postgres-ə uğurla qoşulduq!")

conn.close()   # işimiz bitdi — bağlantını bağlayırıq

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy import Column, Integer, String, Boolean, DateTime


# 1. Engine — bağlantı hovuzunu idarə edir
# echo=True etsəniz, arxa planda gedən SQL-ləri görəcəksiniz (debug üçün)
# postgresql://istifadəçi:şifrə@host:port/database_adı
engine = create_engine("postgresql+psycopg2://postgres:Vusal9696=@localhost:5432/ai_course3")

# 3. Session fabrikası
# autocommit=False → dəyişiklikləri özümüz commit etməliyik
SessionLocal = sessionmaker(bind=engine)

# 4. Baza sinifi — bütün modellərimiz bunu miras alacaq
Base = declarative_base()

from sqlalchemy import Column, Integer, String, Boolean, DateTime
from datetime import datetime


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    ad = Column(String(50), nullable=False, unique=True)
    email = Column(String(100), nullable=False, unique=True)

    def __repr__(self):
        return f"<User(id={self.id}, ad='{self.ad}', email='{self.email}')>"


# Cədvəli bazada yarat (mövcud deyilsə)
Base.metadata.create_all(bind=engine)

# db = SessionLocal()
#
#     # 1. Python obyekti yaradırıq (hələ bazaya yazılmır!)
# istifadeci = User(
#         ad="ali",
#         email="ali@mail.ru",
# )
#
# # 2. Sessiyanın "izləmə siyahısına" əlavə edirik
# db.add(istifadeci)
#
# # 3. TƏSDİQLƏYİRİK — məlumat ancaq indi bazaya yazılır
# db.commit()
#
# # 4. Bazanın təyin etdiyi yeni ID-ni obyektə yükləyirik
# db.refresh(istifadeci)
#
# print(f"Yaradıldı! ID: {istifadeci.id}")  # Çıxış: Yaradıldı! ID: 42
#
# db.close()      # Resursu həmişə buraxmaq lazımdır!

# db = SessionLocal()
#
#     # 1. Python obyekti yaradırıq (hələ bazaya yazılmır!)
# istifadeci2 = User(
#         ad="vali",
#         email="vali@mail.ru",
# )
#
# # 2. Sessiyanın "izləmə siyahısına" əlavə edirik
# db.add(istifadeci2)
#
# # 3. TƏSDİQLƏYİRİK — məlumat ancaq indi bazaya yazılır
# db.commit()
#
# # 4. Bazanın təyin etdiyi yeni ID-ni obyektə yükləyirik
# db.refresh(istifadeci2)
#
# print(f"Yaradıldı! ID: {istifadeci2.id}")  # Çıxış: Yaradıldı! ID: 42
#
# db.close()      # Resursu həmişə buraxmaq lazımdır!

# db = SessionLocal()
#
# # Hamısını gətir
# users = db.query(User).all()
# print(users)
#
# # ID ilə tap
# user = db.query(User).filter(User.id == 1).first()
# print(user)
#
# db.close()


# db = SessionLocal()
#
# # UPDATE
# user = db.query(User).filter(User.id == 1).first()
# if user:
#     user.ad= "pirvali"
#     db.commit()
#     db.refresh(user)
#     print(f"Yeniləndi: {user.ad}")
#
# db.close()

db = SessionLocal()

# DELETE
user = db.query(User).filter(User.id == 1).first()
if user:
    db.delete(user)
    db.commit()
    print("Silindi.")

db.close()

