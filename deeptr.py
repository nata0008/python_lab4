from trans_pack.module3 import TransLate, LangDetect, CodeLang, LanguageList

def main():
    print("--- Тест Модуля 3 (deep_translator + langdetect) ---")
    
    print("1. Переклад:")
    print(TransLate("Привіт, як справи?", "uk", "es"))
    
    print("\n2. Визначення мови:")
    print(LangDetect("Hola a todos", "all"))
    
    print("\n3. Код та назва мови:")
    print(CodeLang("ukrainian"))
    print(CodeLang("uk"))
    
    print("\n4. Таблиця:")
    print(LanguageList("screen", "Добрий день"))

if __name__ == "__main__":
    main()