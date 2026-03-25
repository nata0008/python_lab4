from trans_pack.module2 import TransLate, LangDetect, CodeLang, LanguageList

def main():
    print("--- Тест Модуля 2 ---")
    print("1. Переклад:")
    print(TransLate("Привіт, як справи?", "uk", "es"))
    
    print("\n2. Визначення мови:")
    print(LangDetect("Hola", "all"))
    
    print("\n3. Код та назва мови:")
    print(CodeLang("Ukrainian"))
    print(CodeLang("uk"))
    
    print("\n4. Таблиця:")
    print(LanguageList("screen", "Добрий день"))

if __name__ == "__main__":
    main()