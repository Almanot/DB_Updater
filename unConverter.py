import json
import html
from bs4 import BeautifulSoup

def decode_html(obj, strip_tags=False):
    if isinstance(obj, str):
        # Раскодируем HTML-сущности (&lt; -> <, &amp; -> & и т.д.)
        decoded = html.unescape(obj)
        if strip_tags:
            # Убираем теги, оставляем только текст
            decoded = BeautifulSoup(decoded, "html.parser").get_text()
        return decoded
    elif isinstance(obj, list):
        return [decode_html(item, strip_tags) for item in obj]
    elif isinstance(obj, dict):
        return {k: decode_html(v, strip_tags) for k, v in obj.items()}
    else:
        return obj
    
def decode_html_in_file(encodedFilePath, decodedFilePath, strip_tags=False):
    # Читаем исходный файл
    with open(encodedFilePath, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Декодируем HTML сущности и, при необходимости, убираем теги
    decoded_data = decode_html(data, strip_tags)

    # Сохраняем результат
    with open(decodedFilePath, "w", encoding="utf-8") as f:
        json.dump(decoded_data, f, ensure_ascii=False, indent=2)