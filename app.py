import streamlit as st
import streamlit.components.v1 as components
import json
import os
import inspect

# Настройка страницы
st.set_page_config(
    page_title="MortalInk",
    layout="wide"
)

# Определение пути к базе данных
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(CURRENT_DIR, "database.json")

# Инициализация темы (базовая — темная)
if "theme" not in st.session_state:
    st.session_state["theme"] = "dark"

def toggle_theme():
    if st.session_state["theme"] == "dark":
        st.session_state["theme"] = "light"
    else:
        st.session_state["theme"] = "dark"

# Боковая панель: минималистичная кнопка Солнце / Луна
with st.sidebar:
    if st.session_state["theme"] == "dark":
        button_symbol = "☼"
        button_help = "Включить светлую тему"
    else:
        button_symbol = "☽"
        button_help = "Включить темную тему"
    
    st.button(
        button_symbol,
        on_click=toggle_theme,
        help=button_help,
        use_container_width=True
    )

# Цветовая палитра
if st.session_state["theme"] == "light":
    bg_main = "#DCE2E8"
    bg_sidebar = "#CFD6DE"
    accent_rose = "#490206"
    text_main = "#100E11"
    text_muted = "#444C52"
    border_color = "#B8C1CA"
    card_bg = "rgba(255, 255, 255, 0.55)"
    select_bg = "#EFF3F6"
    
    red_border = "#4D1824"
    red_bg = "rgba(77, 24, 36, 0.12)"
    red_text = "#360A13"
    
    yellow_border = "#8A786E"
    yellow_bg = "rgba(138, 120, 110, 0.16)"
    yellow_text = "#2C231E"
    
    green_border = "#3C403F"
    green_bg = "rgba(60, 64, 63, 0.16)"
    green_text = "#141716"
else:
    bg_main = "#100E11"
    bg_sidebar = "#09080A"
    accent_rose = "#99222A"
    text_main = "#DCE2E8"
    text_muted = "#9AA2A9"
    border_color = "#322A2E"
    card_bg = "rgba(26, 21, 24, 0.7)"
    select_bg = "#1A171B"
    
    red_border = "#852C3E"
    red_bg = "rgba(77, 24, 36, 0.45)"
    red_text = "#F0D0D7"
    
    yellow_border = "#A89588"
    yellow_bg = "rgba(138, 120, 110, 0.35)"
    yellow_text = "#F4EDE8"
    
    green_border = "#5C6664"
    green_bg = "rgba(60, 64, 63, 0.45)"
    green_text = "#DFE6E4"

# Стили оформления
st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Bodoni+Moda:opsz,wght@6..96,900&display=swap');

    html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"], .main {{
        background-color: {bg_main} !important;
        color: {text_main} !important;
    }}

    html, body, p, span, label, li {{
        font-size: 1.22rem !important;
        line-height: 1.38 !important;
    }}

    section[data-testid="stSidebar"], [data-testid="stSidebarContent"] {{
        background-color: {bg_sidebar} !important;
        border-right: 1px solid {border_color} !important;
    }}

    div[data-testid="stSidebar"] button {{
        font-size: 2.0rem !important;
        padding: 4px 10px !important;
        background-color: {card_bg} !important;
        border: 2px solid {border_color} !important;
        border-radius: 8px !important;
        color: {text_main} !important;
        line-height: 1.1 !important;
        cursor: pointer;
    }}

    .hero-title {{
        font-family: 'Bodoni MT Black', 'Bodoni MT', 'Bodoni Moda', serif !important;
        font-size: clamp(4.5rem, 11vw, 9.5rem) !important;
        font-weight: 900 !important;
        text-align: center !important;
        width: 100% !important;
        line-height: 0.95 !important;
        letter-spacing: -0.02em !important;
        text-transform: uppercase !important;
        color: {accent_rose} !important;
        margin-top: -30px !important;
        margin-bottom: 20px !important;
        user-select: none;
    }}

    .project-desc {{
        font-size: 1.35rem !important;
        line-height: 1.4 !important;
        text-align: justify;
        width: 100% !important;
        margin-bottom: 14px !important;
        color: {text_main};
    }}

    .disclaimer {{
        font-size: 0.95rem !important;
        color: {text_muted};
        line-height: 1.35 !important;
        border-top: 1px solid {border_color};
        padding-top: 12px;
        margin-bottom: 30px !important;
        width: 100% !important;
        text-align: justify;
    }}

    h2 {{
        font-size: 2.2rem !important;
        color: {text_main} !important;
        margin-top: 15px !important;
        margin-bottom: 10px !important;
        line-height: 1.2 !important;
    }}

    h3 {{
        font-size: 1.65rem !important;
        color: {accent_rose} !important;
        margin-top: 20px !important;
        margin-bottom: 8px !important;
        line-height: 1.25 !important;
    }}

    .stMarkdown ul li {{
        font-size: 1.25rem !important;
        line-height: 1.38 !important;
        margin-bottom: 5px !important;
    }}

    div[data-testid="stSelectbox"] {{
        margin-bottom: 22px;
    }}

    div[data-testid="stSelectbox"] label p {{
        font-size: 1.45rem !important;
        font-weight: 700 !important;
        color: {text_main} !important;
        margin-bottom: 8px !important;
        line-height: 1.2 !important;
    }}

    div[data-baseweb="select"] {{
        min-height: 64px !important;
        background-color: {select_bg} !important;
        border: 2px solid {border_color} !important;
        border-radius: 8px !important;
        cursor: pointer !important;
    }}

    div[data-baseweb="select"] div,
    div[data-baseweb="select"] span {{
        font-size: 1.4rem !important;
        line-height: 1.3 !important;
        color: {text_main} !important;
    }}

    /* Полная визуальная блокировка курсора ввода */
    div[data-baseweb="select"] input {{
        caret-color: transparent !important;
        cursor: pointer !important;
        user-select: none !important;
    }}

    /* Увеличенный шрифт вариантов выпадающего списка */
    ul[data-testid="stSelectboxVirtualDropdown"] li,
    ul[role="listbox"] li,
    div[data-baseweb="menu"] li,
    div[role="option"] {{
        font-size: 1.35rem !important;
        line-height: 1.35 !important;
        padding-top: 10px !important;
        padding-bottom: 10px !important;
    }}

    .preview-grid {{
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
        gap: 20px;
        margin-top: 25px;
    }}

    .preview-card {{
        background: {card_bg};
        border: 1px solid {border_color};
        border-radius: 8px;
        padding: 22px;
        border-top: 5px solid {accent_rose};
    }}

    .preview-card-num {{
        font-size: 1.0rem;
        font-weight: 800;
        color: {accent_rose};
        text-transform: uppercase;
        letter-spacing: 0.08em;
    }}

    .preview-card-title {{
        font-size: 1.4rem;
        font-weight: 700;
        margin-top: 6px;
        line-height: 1.25;
        color: {text_main};
    }}

    .summary-card {{
        background-color: {card_bg};
        border-left: 5px solid {accent_rose};
        padding: 18px 24px;
        border-radius: 4px;
        margin: 15px 0 25px 0;
        font-size: 1.25rem;
        line-height: 1.4;
    }}
    .summary-title {{
        font-weight: 800;
        color: {accent_rose};
        text-transform: uppercase;
        font-size: 0.95rem;
        letter-spacing: 0.08em;
        margin-bottom: 6px;
    }}

    .restriction-box {{
        border-radius: 8px;
        padding: 18px 20px;
        border-width: 2px;
        border-style: solid;
        height: 100%;
        min-height: 140px;
        box-sizing: border-box;
    }}
    .restriction-box.red {{
        border-color: {red_border};
        background-color: {red_bg};
        color: {red_text};
    }}
    .restriction-box.yellow {{
        border-color: {yellow_border};
        background-color: {yellow_bg};
        color: {yellow_text};
    }}
    .restriction-box.green {{
        border-color: {green_border};
        background-color: {green_bg};
        color: {green_text};
    }}
    .restriction-label {{
        font-weight: 800;
        font-size: 1.05rem;
        letter-spacing: 0.08em;
        margin-bottom: 8px;
        text-transform: uppercase;
    }}
    .restriction-text {{
        font-size: 1.15rem;
        line-height: 1.38;
    }}

    hr {{
        border-color: {border_color} !important;
        margin: 28px 0 !important;
    }}
@media (max-width: 768px) {{
        .hero-title {{
            font-size: clamp(2.4rem, 12vw, 3.6rem) !important;
            margin-top: -10px !important;
            margin-bottom: 12px !important;
        }}
        html, body, p, span, label, li, .stMarkdown ul li {{
            font-size: 1.0rem !important;
            line-height: 1.4 !important;
        }}
        .project-desc {{
            font-size: 1.02rem !important;
            text-align: left !important;
        }}
        .disclaimer {{
            font-size: 0.85rem !important;
            text-align: left !important;
        }}
        h2 {{
            font-size: 1.5rem !important;
        }}
        h3 {{
            font-size: 1.25rem !important;
        }}
        div[data-testid="stSelectbox"] label p {{
            font-size: 1.1rem !important;
        }}
        div[data-baseweb="select"] {{
            min-height: 48px !important;
        }}
        div[data-baseweb="select"] div,
        div[data-baseweb="select"] span {{
            font-size: 1.05rem !important;
        }}
        .preview-grid {{
            grid-template-columns: 1fr !important;
            gap: 12px !important;
        }}
        .preview-card {{
            padding: 14px !important;
        }}
        .restriction-box {{
            min-height: auto !important;
            padding: 14px !important;
            margin-bottom: 10px !important;
        }}
    }}
</style>
""", unsafe_allow_html=True)

# Скрипт гарантированной блокировки печати в списках
components.html("""
<script>
function lockInputs() {
    try {
        const doc = window.parent.document;
        const inputs = doc.querySelectorAll('div[data-baseweb="select"] input');
        inputs.forEach(input => {
            input.readOnly = true;
            input.setAttribute('readonly', 'readonly');
            input.setAttribute('inputmode', 'none');
            input.onkeydown = function(e) {
                e.preventDefault();
                return false;
            };
        });
    } catch(e) {}
}
setInterval(lockInputs, 200);
</script>
""", height=0, width=0)

# Проверка поддержки отключения встроенного поиска Streamlit
select_kwargs = {}
if "filter_mode" in inspect.signature(st.selectbox).parameters:
    select_kwargs["filter_mode"] = None

# Загрузка базы данных
if not os.path.exists(DB_PATH):
    st.error("Файл database.json не найден рядом с app.py.")
    st.stop()

try:
    with open(DB_PATH, "r", encoding="utf-8") as f:
        database = json.load(f)
except Exception as e:
    st.error(f"Ошибка чтения database.json: {e}")
    st.stop()

# Главный экран
st.markdown('<div class="hero-title">MortalInk</div>', unsafe_allow_html=True)

st.markdown("""
<div class="project-desc">
    Интерактивный физиологический и психофизиологический справочник для писателей, сценаристов и авторов художественных текстов. Сервис помогает достоверно описывать механику ранений, динамику токсических поражений, шок и истощение персонажей с опорой на биохимию и клиническую медицину.
</div>
<div class="disclaimer">
    Предупреждение: все материалы проекта носят исключительно художественный, ознакомительный и развлекательный характер. Информация предназначена исключительно для авторов художественной литературы в целях достоверного описания сцен в книгах и сценариях. Автор проекта не несет ответственности за любое практическое применение, толкование или использование представленных данных вне рамок литературного творчества. Материалы не являются медицинской инструкцией или руководством к действию.
</div>
""", unsafe_allow_html=True)

# 1. Выбор каталога
cat_map = {k.replace("Категория ", ""): k for k in database.keys()}
cat_display_options = ["-- Выберите каталог --"] + list(cat_map.keys())

selected_cat_display = st.selectbox(
    "Каталог:",
    options=cat_display_options,
    index=0,
    **select_kwargs
)

if selected_cat_display == "-- Выберите каталог --":
    st.markdown("""
    <div class="preview-grid">
        <div class="preview-card">
            <div class="preview-card-num">Раздел 1</div>
            <div class="preview-card-title">Травмы и ранения</div>
        </div>
        <div class="preview-card">
            <div class="preview-card-num">Раздел 2</div>
            <div class="preview-card-title">Токсикология</div>
        </div>
        <div class="preview-card">
            <div class="preview-card-num">Раздел 3</div>
            <div class="preview-card-title">Физическое истощение и среды</div>
        </div>
        <div class="preview-card">
            <div class="preview-card-num">Раздел 4</div>
            <div class="preview-card-title">Психофизиология</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.stop()

# 2. Выбор подкаталога
real_category_key = cat_map[selected_cat_display]
subcat_options = ["-- Выберите состояние персонажа --"] + list(database[real_category_key].keys())

selected_sub = st.selectbox(
    "Подкаталог:",
    options=subcat_options,
    index=0,
    **select_kwargs
)

if selected_sub == "-- Выберите состояние персонажа --":
    st.stop()

# 3. Отрисовка карточки
card = database[real_category_key][selected_sub]

st.markdown("---")
st.markdown(f"<h2>{selected_sub}</h2>", unsafe_allow_html=True)

# Краткая справка
st.markdown(f"""
<div class="summary-card">
    <div class="summary-title">Краткая справка</div>
    <div>{card.get('Краткая справка', '')}</div>
</div>
""", unsafe_allow_html=True)

# 1. Физиологические маркеры
st.subheader("1. Физиологические маркеры")
for marker in card.get("Физиологические маркеры", []):
    st.markdown(f"- {marker}")

st.markdown("---")

# 2. Сенсорика и восприятие
st.subheader("2. Сенсорика и восприятие")
for sense, desc in card.get("Сенсорика и восприятие", {}).items():
    st.markdown(f"**{sense}:** {desc}")

st.markdown("---")

# 3. Двигательные ограничения
st.subheader("3. Двигательные ограничения")
motor = card.get("Двигательные ограничения", {})

col_red, col_yellow, col_green = st.columns(3)

with col_red:
    st.markdown(f"""
    <div class="restriction-box red">
        <div class="restriction-label">НЕ МОЖЕТ</div>
        <div class="restriction-text">{motor.get('Не может', '')}</div>
    </div>
    """, unsafe_allow_html=True)

with col_yellow:
    st.markdown(f"""
    <div class="restriction-box yellow">
        <div class="restriction-label">С ТРУДОМ</div>
        <div class="restriction-text">{motor.get('С трудом', '')}</div>
    </div>
    """, unsafe_allow_html=True)

with col_green:
    st.markdown(f"""
    <div class="restriction-box green">
        <div class="restriction-label">ДОСТУПНО</div>
        <div class="restriction-text">{motor.get('Доступно', '')}</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# 4. Словарь авторов
st.subheader("4. Словарь авторов")
for part, words in card.get("Словарь авторов", {}).items():
    st.markdown(f"**{part}:** {words}")
