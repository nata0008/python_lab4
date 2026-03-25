import os
import json
import re
import importlib
import asyncio

def get_file_info(file_path):
    if not os.path.exists(file_path):
        return None
    
    size = os.path.getsize(file_path)
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    chars = len(content)
    sentences = re.split(r'(?<=[.!?])\s+', content.strip())
    sentences = [s for s in sentences if s]
    
    return {
        "size": size,
        "chars": chars,
        "sentences": sentences,
        "full_content": content
    }

async def main():
    # Зчитування конфігурації
    try:
        with open('config.json', 'r', encoding='utf-8') as f:
            cfg = json.load(f)
    except FileNotFoundError:
        print("Помилка: Конфігураційний файл не знайдено.")
        return

    # Отримання інформації про файл
    info = get_file_info(cfg['text_file'])
    if not info:
        print(f"Помилка: Файл {cfg['text_file']} відсутній.")
        return

    # Динамічно імпортуємо обраний модуль з папки
    try:
        mod_name = cfg['module']
        translator_mod = importlib.import_module(f"trans_pack.{mod_name}")
    except ImportError:
        print(f"Помилка: Модуль {mod_name} не знайдено в пакеті trans_pack.")
        return

    if mod_name == "module1":
        lang_orig = await translator_mod.LangDetect(info['full_content'], set="lang")
    else:
        lang_orig = translator_mod.LangDetect(info['full_content'], set="lang")

    print(f"Назва файлу: {cfg['text_file']}")
    print(f"Розмір файлу: {info['size']} байт")
    print(f"Кількість символів: {info['chars']}")
    print(f"Кількість речень: {len(info['sentences'])}")
    print(f"Мова тексту: {lang_orig}")
    print("-" * 30)

    # Відбір речень для перекладу
    count_to_translate = min(len(info['sentences']), cfg['max_sentences'])
    text_to_translate = " ".join(info['sentences'][:count_to_translate])

    # Виконання перекладу 
    try:
        if mod_name == "module1":
            translated = await translator_mod.TransLate(text_to_translate, "auto", cfg['target_lang'])
        else:
            translated = translator_mod.TransLate(text_to_translate, "auto", cfg['target_lang'])
        
        #  Вивід результату 
        if cfg['output'] == "screen":
            print(f"Мова перекладу: {cfg['target_lang']}")
            print(f"Використаний модуль: {mod_name}")
            print(f"Результат:\n{translated}")
        
        elif cfg['output'] == "file":
            base_name = os.path.splitext(cfg['text_file'])[0]
            out_file_name = f"{base_name}_{cfg['target_lang']}.txt"
            
            with open(out_file_name, 'w', encoding='utf-8') as f:
                f.write(translated)
            print("Ok")
            
    except Exception as e:
        print(f"Сталася помилка при перекладі: {e}")

if __name__ == "__main__":
    asyncio.run(main())