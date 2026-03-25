from deep_translator import GoogleTranslator
from langdetect import detect_langs

# Отримуємо словник мов {назва: код}
langs_dict = GoogleTranslator().get_supported_languages(as_dict=True)

def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        translator = GoogleTranslator(source=scr, target=dest)
        return translator.translate(text)
    except Exception as e:
        return str(e)

def LangDetect(text: str, set: str = "all") -> str:
    try:
        # detect_langs повертає список ймовірностей, беремо першу (найбільшу)
        res = detect_langs(text)[0]
        if set == "lang":
            return res.lang
        if set == "confidence":
            return str(res.prob)
        return f"{res.lang}, {res.prob}"
    except Exception as e:
        return str(e)

def CodeLang(lang: str) -> str:
    try:
        lang = lang.lower()
        # Якщо передали код (наприклад 'uk'), шукаємо назву
        if lang in langs_dict.values():
            for name, code in langs_dict.items():
                if code == lang:
                    return name.capitalize()
        # Якщо передали назву, повертаємо код
        if lang in langs_dict:
            return langs_dict[lang]
        return "Error"
    except Exception as e:
        return str(e)

def LanguageList(out: str = "screen", text: str = "") -> str:
    try:
        output = ""
        
        if text == "":
            output += f"{'N':<5}{'Language':<15}{'ISO-639 code':<15}\n"
            output += "-" * 35 + "\n"
        else:
            output += f"{'N':<5}{'Language':<15}{'ISO-639 code':<15}{'Text'}\n"
            output += "-" * 55 + "\n"

        n = 1
        for name, code in langs_dict.items():
            tr = ""
            if text != "":
                try:
                    tr = GoogleTranslator(source='auto', target=code).translate(text)
                except:
                    tr = "Error"

            if text == "":
                output += f"{n:<5}{name.capitalize():<15}{code:<15}\n"
            else:
                output += f"{n:<5}{name.capitalize():<15}{code:<15}{tr}\n"
            n += 1

        if out == "file":
            with open("languages3.txt", "w", encoding="utf-8") as f:
                f.write(output)
        else:
            print(output)
            
        return "Ok"
    except Exception as e:
        return str(e)