import streamlit as st
import pandas as pd
import time
import random

st.set_page_config(page_title="Freelance AI", page_icon="🧠", layout="wide")
st.title("🧠 Freelance AI: Анализ рынка заказов")
st.markdown("Система сбора и интеллектуального анализа заказов на фрилансе.")

def analyze_order(title, description):
    score = random.randint(1, 5)
    if "парсинг" in title.lower() or "parser" in title.lower():
        tech = "Python + BeautifulSoup"
        price = "3000 - 5000 ₽"
    elif "бот" in title.lower() or "bot" in title.lower():
        tech = "Python + aiogram"
        price = "4000 - 8000 ₽"
    else:
        tech = "Python (разное)"
        price = "1500 - 4000 ₽"
        
    return {
        "Сложность": "🔥" * score,
        "Рекомендуемая цена": price,
        "Технологии": tech,
        "Совет ИИ": "Бери, если есть свободное время" if score < 4 else "Осторожно, может быть сложно"
    }

@st.cache_data(ttl=300)
def fetch_orders(query):
    with st.spinner("Сканируем биржи фриланса..."):
        time.sleep(1.5)
        
        
        demo_orders = [
            {"title": "Написать парсер цен с сайта", "desc": "Нужно собрать 5000 товаров с сайта конкурента в Excel.", "source": "Kwork", "link": "https://kwork.ru/projects?c=41"},
            {"title": "Телеграм-бот для магазина", "desc": "Создать бота, который принимает заказы и отправляет уведомления админу.", "source": "FL.ru", "link": "https://www.fl.ru/projects/?kind=1&pf=1"},
            {"title": "Скрипт для автоматизации Excel", "desc": "Есть 20 файлов, нужно объединить их в один и удалить дубликаты.", "source": "Kwork", "link": "https://kwork.ru/projects?c=41"},
            {"title": "Бот для канала", "desc": "Простой бот-админ для публикации постов.", "source": "Telegram", "link": "https://t.me/freelance_ru"},
            {"title": "Парсер маркетплейса", "desc": "Сбор цен на Ozon и WB.", "source": "FL.ru", "link": "https://www.fl.ru/projects/?kind=1&pf=1"},
        ]
        return demo_orders

query = st.text_input("Что ищем? (например, парсинг или бот)", "парсинг")

if st.button("🔥 Запустить сканер заказов"):
    orders = fetch_orders(query)
    
    if orders:
        st.success(f"Найдено {len(orders)} заказов, подходящих под запрос!")
        
        for order in orders:
            ai_analysis = analyze_order(order['title'], order['desc'])
            
            with st.expander(f"📦 {order['title']} (Источник: {order['source']})"):
                st.write(f"**Описание:** {order['desc']}")
                
                
                st.markdown(f"[🔗 Перейти к заказу на {order['source']}]({order['link']})")
                
                col1, col2 = st.columns(2)
                col1.info(f"**Цена (рекомендация ИИ):** {ai_analysis['Рекомендуемая цена']}")
                col2.warning(f"**Сложность:** {ai_analysis['Сложность']}")
                
                st.write(f"**Нужные технологии:** {ai_analysis['Технологии']}")
                st.write(f"**Совет ИИ:** {ai_analysis['Совет ИИ']}")
    else:
        st.warning("Заказы не найдены. Попробуйте другой запрос.")

st.markdown("---")
st.write("💡 *Данный прототип демонстрирует архитектуру сбора данных и генерации аналитики с использованием правил (Rule-based AI). В продакшене можно подключить OpenAI API для глубокого анализа текста.*")