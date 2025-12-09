from sqlmodel import SQLModel
from database import engine
from models import *

print("Создание таблиц...")
SQLModel.metadata.create_all(engine)
print("Таблицы созданы успешно!")