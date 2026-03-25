import asyncio
from trans_pack.module1 import TransLate, LangDetect, CodeLang, LanguageList

async def main():
    print("1. Переклад:")
    print(await TransLate("Привіт, як справи?", "uk", "es"))
    
    print("\n2. Визначення мови:")
    print(await LangDetect("Hola", "all"))
    
    print("\n3. Код та назва мови:")
    print(await CodeLang("Ukrainian"))
    print(await CodeLang("uk"))
    
    print("\n4. Таблиця:")
    print(await LanguageList("screen", "Добрий день"))

if __name__ == "__main__":
    asyncio.run(main())