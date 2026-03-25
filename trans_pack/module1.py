import asyncio
from googletrans import Translator, LANGUAGES

translator = Translator()

async def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        if scr == 'auto':
            res = await translator.translate(text, dest=dest)
        else:
            res = await translator.translate(text, src=scr, dest=dest)
        return res.text
    except Exception as e:
        return str(e)

async def LangDetect(text: str, set: str = "all") -> str:
    try:
        res = await translator.detect(text)
        if set == "lang":
            return res.lang
        if set == "confidence":
            return str(res.confidence)
        return f"{res.lang}, {res.confidence}"
    except Exception as e:
        return str(e)

async def CodeLang(lang: str) -> str:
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

async def get_trans(text: str, code: str):
    try:
        res = await translator.translate(text, dest=code)
        return code, res.text
    except:
        return code, ""

async def LanguageList(out: str = "screen", text: str = "") -> str:
    try:
        lines = []
        if text == "":
            lines.append(f"{'N':<4}{'Language':<15}{'ISO-639 code':<15}")
            lines.append("-" * 34)
        else:
            lines.append(f"{'N':<4}{'Language':<15}{'ISO-639 code':<15}{'Text'}")
            lines.append("-" * 50)

        translations = {}
        if text != "":
            tasks = [get_trans(text, c) for c in LANGUAGES.keys()]
            results = await asyncio.gather(*tasks)
            translations = dict(results)

        n = 1
        for c, name in LANGUAGES.items():
            tr = translations.get(c, "")
            if text == "":
                lines.append(f"{n:<4}{name.capitalize():<15}{c:<15}")
            else:
                lines.append(f"{n:<4}{name.capitalize():<15}{c:<15}{tr}")
            n += 1

        output = "\n".join(lines)

        if out == "file":
            with open("languages.txt", "w", encoding="utf-8") as f:
                f.write(output)
        else:
            print(output)
        
        return "Ok"
    except Exception as e:
        return str(e)