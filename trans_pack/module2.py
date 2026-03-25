import sys
from googletrans import Translator, LANGUAGES

# Та сама перевірка версії Python із завдання
if sys.version_info >= (3, 13):
    print("Увага: Версія Python >= 3.13. Модуль googletrans==3.1.0a0 може не працювати!")

translator = Translator()

def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        if scr == 'auto':
            res = translator.translate(text, dest=dest)
        else:
            res = translator.translate(text, src=scr, dest=dest)
        return res.text
    except Exception as e:
        return str(e)

def LangDetect(text: str, set: str = "all") -> str:
    try:
        res = translator.detect(text)
        if set == "lang":
            return res.lang
        if set == "confidence":
            return str(res.confidence)
        return f"{res.lang}, {res.confidence}"
    except Exception as e:
        return str(e)

def CodeLang(lang: str) -> str:
    try:
        lang = lang.lower()
        if lang in LANGUAGES:
            return LANGUAGES[lang].capitalize()
        for c, n in LANGUAGES.items():
            if n.lower() == lang:
                return c
        return "Error"
    except Exception as e:
        return str(e)

def LanguageList(out: str = "screen", text: str = "") -> str:
    try:
        lines = []
        if text == "":
            lines.append(f"{'N':<4}{'Language':<15}{'ISO-639 code':<15}")
            lines.append("-" * 34)
        else:
            lines.append(f"{'N':<4}{'Language':<15}{'ISO-639 code':<15}{'Text'}")
            lines.append("-" * 50)

        n = 1
        for c, name in LANGUAGES.items():
            tr = ""
            if text != "":
                res = translator.translate(text, dest=c)
                tr = res.text
            
            if text == "":
                lines.append(f"{n:<4}{name.capitalize():<15}{c:<15}")
            else:
                lines.append(f"{n:<4}{name.capitalize():<15}{c:<15}{tr}")
            n += 1

        output = "\n".join(lines)

        if out == "file":
            with open("languages2.txt", "w", encoding="utf-8") as f:
                f.write(output)
        else:
            print(output)
        
        return "Ok"
    except Exception as e:
        return str(e)