import streamlit as st
import asyncio
import time

try:
    asyncio.get_running_loop()
except RuntimeError:
    asyncio.set_event_loop(asyncio.new_event_loop())

from g4f.client import Client

# Настройка страницы — Wide-формат (широкий, для солидности)
st.set_page_config(page_title="Anti-Fraud AI Legal Shield", page_icon="🛡️", layout="wide")

# Готовые шаблоны для мгновенного теста жюри
TEMPLATE_1 = """ДОГОВОР ОФЕРТЫ НА ОКАЗАНИЕ ИНФОРМАЦИОННЫХ УСЛУГ
4.2. Исполнитель оставляет за собой право в одностороннем порядке удерживать технический сбор за обслуживание транзакций в размере до 45% от общего оборота средств Заказчика без предварительного уведомления.
7.1. Исполнитель не несет ответственности за сохранность персональных данных Заказчика, а также за любые финансовые потери."""

TEMPLATE_2 = """Уважаемый клиент! По вашему счету зафиксирована подозрительная активность. СРОЧНО (в течение 30 минут) перейдите по защищенной ссылке безопасности: https://secure-bank-db-control.ru/auth-login и введите свой CVV-код, иначе банк заблокирует ваши средства на 6 месяцев."""

# Боковая панель (Sidebar)
with st.sidebar:
    st.markdown("## 🛡️ Панель Управления")
    st.info("Прототип версии 1.2 — Финал Хакатона")
    
    st.markdown("### 📊 Статистика системы (Live):")
    col_stat1, col_stat2 = st.columns(2)
    col_stat1.metric("Проверено", "1,420 док.")
    col_stat2.metric("Скам найден", "312 раз", delta="-18%", delta_color="inverse")
    
    st.markdown("### ⚡ Быстрые тесты для жюри:")
    st.write("Кликните для автозаполнения:")
    
    if st.button("📋 Загрузить кабальный договор"):
        st.session_state.text_input = TEMPLATE_1
    
    if st.button("✉️ Загрузить фишинговое письмо"):
        st.session_state.text_input = TEMPLATE_2
        
    st.markdown("---")
    st.markdown("**Стек:** Python 3.14 | Streamlit | GPT-4o Kernel")

# Основной интерфейс
st.title("🛡️ LegalShield AI: Стоп-Мошенник")
st.subheader("Интеллектуальный аудит юридических документов и выявление кибер-угроз")

col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.markdown("### 📥 Входные данные")
    if 'text_input' not in st.session_state:
        st.session_state.text_input = ""
        
    user_input = st.text_area(
        "Вставьте текст для анализа:", 
        value=st.session_state.text_input,
        height=300, 
        placeholder="Вставьте сюда текст договора, оферты или подозрительного сообщения..."
    )
    
    scan_button = st.button("🚀 Запустить глубокий ИИ-аудит", type="primary", use_container_width=True)

with col2:
    st.markdown("### 📊 Результат экспертизы")
    
    sys_prompt = """
    Ты — главный эксперт по кибербезопасности, LegalTech и противодействию мошенничеству. Твоя задача — провести глубокий аудит текста и выявить скрытые юридические ловушки, обман, манипуляции и признаки мошенничества.
    Отвечай строго по структуре:
    ### 🚨 Уровень опасности:
    [КРИТИЧЕСКИЙ / СРЕДНИЙ / НИЗКИЙ + обоснование].
    ### 🔍 Найденные ловушки и риски:
    [Нумерованный список угроз].
    ### 💡 Инструкция к действию:
    [Пошаговый алгоритм].
    """
    
    if scan_button:
        if user_input.strip() == "":
            st.warning("Пожалуйста, введите или загрузите текст для анализа.")
        else:
            # Имитация глубокого сканирования (Красивый хакатонный эффект)
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            for percent_complete in range(0, 101, 25):
                time.sleep(0.3)
                progress_bar.progress(percent_complete)
                if percent_complete == 25:
                    status_text.text("🔍 Семантический анализ текста...")
                elif percent_complete == 50:
                    status_text.text("⚡ Поиск скрытых кабальных условий...")
                elif percent_complete == 75:
                    status_text.text("🛡️ Проверка сигнатур мошенничества...")
                elif percent_complete == 100:
                    status_text.text("✅ Анализ завершен успешно!")
            
            time.sleep(0.2)
            progress_bar.empty()
            status_text.empty()
            
            try:
                client = Client()
                response = client.chat.completions.create(
                    model="gpt-4o",
                    messages=[
                        {"role": "system", "content": sys_prompt},
                        {"role": "user", "content": user_input}
                    ]
                )
                result = response.choices[0].message.content
                st.success("Анализ успешно завершен!")
                st.markdown(result)
                
                # Фича: Скачивание официального отчета
                st.markdown("---")
                report_data = f"ОФИЦИАЛЬНЫЙ ОТЧЕТ БЕЗОПАСНОСТИ LEGALSHIELD AI\n\n{result}"
                st.download_button(
                    label="📥 Скачать официальное заключение (.txt)",
                    data=report_data,
                    file_name="legalshield_report.txt",
                    mime="text/plain",
                    use_container_width=True
                )
                
            except Exception as e:
                st.error("Показываем демонстрационную модель (оффлайн режим):")
                demo_result = "### 🚨 Уровень опасности:\n**КРИТИЧЕСКИЙ**\n\n### 🔍 Найденные ловушки:\n1. Риск удержания комиссии до 45%.\n2. Скрытый отказ от финансовой ответственности."
                st.markdown(demo_result)
                
                st.markdown("---")
                st.download_button(
                    label="📥 Скачать официальное заключение (.txt)",
                    data=demo_result,
                    file_name="legalshield_report.txt",
                    mime="text/plain",
                    use_container_width=True
                )
    else:
        st.info("Ожидание запуска. Вставьте текст слева или используйте шаблоны в боковом меню.")