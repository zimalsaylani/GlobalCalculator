
import streamlit as st
import ast
import operator
import re
import math
import html

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Global Calculator",
    page_icon="🧮",
    layout="centered"
)

# ==========================================
# MULTILINGUAL SYSTEM
# ==========================================

LANGUAGES = {
    "English": {
        "title": "Global Calculator",
        "subtitle": "Simple. Smart. Universal.",
        "language": "Language",
        "display": "DISPLAY",
        "history": "Calculation History",
        "clear_history": "Clear History",
        "empty": "No calculations yet",
        "error": "Invalid calculation",
        "zero": "Cannot divide by zero",
        "ready": "Ready",
        "ac": "AC",
        "delete": "DEL",
        "equal": "Calculate"
    },
    "اردو": {
        "title": "گلوبل کیلکولیٹر",
        "subtitle": "آسان، ذہین اور سب کے لیے",
        "language": "زبان",
        "display": "ڈسپلے",
        "history": "حساب کی تاریخ",
        "clear_history": "تاریخ صاف کریں",
        "empty": "ابھی کوئی حساب نہیں",
        "error": "غلط حساب",
        "zero": "صفر سے تقسیم ممکن نہیں",
        "ready": "تیار",
        "ac": "AC",
        "delete": "DEL",
        "equal": "حساب کریں"
    },
    "العربية": {
        "title": "الحاسبة العالمية",
        "subtitle": "بسيطة وذكية للجميع",
        "language": "اللغة",
        "display": "الشاشة",
        "history": "سجل العمليات",
        "clear_history": "مسح السجل",
        "empty": "لا توجد عمليات بعد",
        "error": "عملية حسابية غير صحيحة",
        "zero": "لا يمكن القسمة على صفر",
        "ready": "جاهز",
        "ac": "AC",
        "delete": "DEL",
        "equal": "احسب"
    },
    "हिन्दी": {
        "title": "ग्लोबल कैलकुलेटर",
        "subtitle": "सरल और स्मार्ट कैलकुलेशन",
        "language": "भाषा",
        "display": "डिस्प्ले",
        "history": "गणना इतिहास",
        "clear_history": "इतिहास साफ करें",
        "empty": "अभी कोई गणना नहीं",
        "error": "गलत गणना",
        "zero": "शून्य से भाग नहीं दे सकते",
        "ready": "तैयार",
        "ac": "AC",
        "delete": "DEL",
        "equal": "गणना करें"
    },
    "Español": {
        "title": "Calculadora Global",
        "subtitle": "Simple, inteligente y universal",
        "language": "Idioma",
        "display": "PANTALLA",
        "history": "Historial",
        "clear_history": "Borrar historial",
        "empty": "Sin cálculos todavía",
        "error": "Cálculo no válido",
        "zero": "No se puede dividir por cero",
        "ready": "Listo",
        "ac": "AC",
        "delete": "DEL",
        "equal": "Calcular"
    },
    "Français": {
        "title": "Calculatrice Globale",
        "subtitle": "Simple, intelligente et universelle",
        "language": "Langue",
        "display": "ÉCRAN",
        "history": "Historique",
        "clear_history": "Effacer l'historique",
        "empty": "Aucun calcul",
        "error": "Calcul invalide",
        "zero": "Division par zéro impossible",
        "ready": "Prêt",
        "ac": "AC",
        "delete": "DEL",
        "equal": "Calculer"
    },
    "Deutsch": {
        "title": "Globaler Rechner",
        "subtitle": "Einfach und intelligent",
        "language": "Sprache",
        "display": "ANZEIGE",
        "history": "Verlauf",
        "clear_history": "Verlauf löschen",
        "empty": "Noch keine Berechnungen",
        "error": "Ungültige Berechnung",
        "zero": "Division durch Null nicht möglich",
        "ready": "Bereit",
        "ac": "AC",
        "delete": "DEL",
        "equal": "Berechnen"
    },
    "中文": {
        "title": "全球计算器",
        "subtitle": "简单、智能、通用",
        "language": "语言",
        "display": "显示屏",
        "history": "计算历史",
        "clear_history": "清除历史",
        "empty": "暂无计算记录",
        "error": "无效计算",
        "zero": "不能除以零",
        "ready": "准备就绪",
        "ac": "AC",
        "delete": "DEL",
        "equal": "计算"
    },
    "日本語": {
        "title": "グローバル電卓",
        "subtitle": "シンプルでスマート",
        "language": "言語",
        "display": "ディスプレイ",
        "history": "計算履歴",
        "clear_history": "履歴を消去",
        "empty": "計算履歴はありません",
        "error": "計算エラー",
        "zero": "ゼロで割ることはできません",
        "ready": "準備完了",
        "ac": "AC",
        "delete": "DEL",
        "equal": "計算"
    },
    "한국어": {
        "title": "글로벌 계산기",
        "subtitle": "간단하고 스마트한 계산",
        "language": "언어",
        "display": "디스플레이",
        "history": "계산 기록",
        "clear_history": "기록 지우기",
        "empty": "계산 기록이 없습니다",
        "error": "잘못된 계산",
        "zero": "0으로 나눌 수 없습니다",
        "ready": "준비 완료",
        "ac": "AC",
        "delete": "DEL",
        "equal": "계산"
    },
    "Türkçe": {
        "title": "Global Hesap Makinesi",
        "subtitle": "Basit ve akıllı hesaplama",
        "language": "Dil",
        "display": "EKRAN",
        "history": "Hesaplama Geçmişi",
        "clear_history": "Geçmişi Temizle",
        "empty": "Henüz hesaplama yok",
        "error": "Geçersiz işlem",
        "zero": "Sıfıra bölünemez",
        "ready": "Hazır",
        "ac": "AC",
        "delete": "DEL",
        "equal": "Hesapla"
    },
    "Português": {
        "title": "Calculadora Global",
        "subtitle": "Simples e inteligente",
        "language": "Idioma",
        "display": "VISOR",
        "history": "Histórico",
        "clear_history": "Limpar histórico",
        "empty": "Nenhum cálculo ainda",
        "error": "Cálculo inválido",
        "zero": "Não é possível dividir por zero",
        "ready": "Pronto",
        "ac": "AC",
        "delete": "DEL",
        "equal": "Calcular"
    },
    "Italiano": {
        "title": "Calcolatrice Globale",
        "subtitle": "Semplice e intelligente",
        "language": "Lingua",
        "display": "DISPLAY",
        "history": "Cronologia",
        "clear_history": "Cancella cronologia",
        "empty": "Nessun calcolo",
        "error": "Calcolo non valido",
        "zero": "Impossibile dividere per zero",
        "ready": "Pronto",
        "ac": "AC",
        "delete": "DEL",
        "equal": "Calcola"
    },
    "Русский": {
        "title": "Глобальный калькулятор",
        "subtitle": "Просто и удобно",
        "language": "Язык",
        "display": "ЭКРАН",
        "history": "История вычислений",
        "clear_history": "Очистить историю",
        "empty": "Пока нет вычислений",
        "error": "Ошибка вычисления",
        "zero": "Деление на ноль невозможно",
        "ready": "Готово",
        "ac": "AC",
        "delete": "DEL",
        "equal": "Вычислить"
    },
    "বাংলা": {
        "title": "গ্লোবাল ক্যালকুলেটর",
        "subtitle": "সহজ এবং স্মার্ট",
        "language": "ভাষা",
        "display": "ডিসপ্লে",
        "history": "গণনার ইতিহাস",
        "clear_history": "ইতিহাস মুছুন",
        "empty": "এখনও কোনো হিসাব নেই",
        "error": "ভুল হিসাব",
        "zero": "শূন্য দিয়ে ভাগ করা যায় না",
        "ready": "প্রস্তুত",
        "ac": "AC",
        "delete": "DEL",
        "equal": "হিসাব করুন"
    }
}


# ==========================================
# GLOBAL NUMBER SYSTEM
# ==========================================

NUMBER_SYSTEMS = {
    "اردو": "۰۱۲۳۴۵۶۷۸۹",
    "العربية": "٠١٢٣٤٥٦٧٨٩",
    "हिन्दी": "०१२३४५६७८९",
    "বাংলা": "০১২৩৪৫৬৭৮৯",
}


def convert_digits(value, language):

    digits = NUMBER_SYSTEMS.get(
        language,
        "0123456789"
    )

    translation = str.maketrans(
        "0123456789",
        digits
    )

    return str(value).translate(translation)


# ==========================================
# SESSION STATE
# ==========================================

defaults = {
    "expression": "",
    "history": [],
    "last_expression": "",
    "last_result": None,
    "error": ""
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ==========================================
# LANGUAGE SELECTION
# ==========================================

language = st.selectbox(
    "🌍 Language / زبان",
    list(LANGUAGES.keys()),
    key="selected_language"
)

T = LANGUAGES[language]

rtl = language in ["اردو", "العربية"]


# ==========================================
# CALCULATION ENGINE
# ==========================================

def safe_calculate(expression):

    expression = expression.replace("×", "*")
    expression = expression.replace("÷", "/")

    expression = re.sub(
        r"(\d+(?:\.\d+)?)%",
        r"(\1/100)",
        expression
    )

    if not re.fullmatch(r"[0-9+\-*/().\s]+", expression):
        raise ValueError("Invalid expression")

    operations = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv
    }

    def evaluate(node):

        if isinstance(node, ast.Constant):
            if type(node.value) not in (int, float):
                raise ValueError("Invalid number")
            return node.value

        if isinstance(node, ast.UnaryOp):
            value = evaluate(node.operand)

            if isinstance(node.op, ast.UAdd):
                return value

            if isinstance(node.op, ast.USub):
                return -value

        if isinstance(node, ast.BinOp):
            left = evaluate(node.left)
            right = evaluate(node.right)

            operation = operations.get(type(node.op))

            if operation is None:
                raise ValueError("Invalid operation")

            return operation(left, right)

        raise ValueError("Invalid expression")

    try:
        tree = ast.parse(expression, mode="eval")
        result = evaluate(tree.body)

        if isinstance(result, bool):
            raise ValueError("Invalid result")

        if isinstance(result, float) and not math.isfinite(result):
            raise ValueError("Invalid result")

        return result

    except ZeroDivisionError:
        raise ValueError(T["zero"])

    except (SyntaxError, TypeError, OverflowError):
        raise ValueError(T["error"])


# ==========================================
# BUTTON FUNCTIONS
# ==========================================

def press(value):

    if value == "AC":
        st.session_state.expression = ""
        st.session_state.last_result = None
        st.session_state.last_expression = ""
        st.session_state.error = ""
        return

    if value == "DEL":
        st.session_state.expression = (
            st.session_state.expression[:-1]
        )
        st.session_state.last_result = None
        st.session_state.error = ""
        return

    if value == "=":
        expression = st.session_state.expression

        if not expression:
            return

        try:
            result = safe_calculate(expression)

            st.session_state.last_expression = expression
            st.session_state.last_result = result

            st.session_state.history.insert(
                0,
                {
                    "expression": expression,
                    "result": result
                }
            )

            st.session_state.history = (
                st.session_state.history[:50]
            )

            st.session_state.expression = format(result, ".12g")
            st.session_state.error = ""

        except ValueError as error:
            st.session_state.error = str(error)

        return

    if st.session_state.last_result is not None:
        if value in "0123456789.":
            st.session_state.expression = ""
        st.session_state.last_result = None
        st.session_state.last_expression = ""

    st.session_state.error = ""
    st.session_state.expression += value


# ==========================================
# DESIGN
# ==========================================

st.markdown("""
<style>

.stApp {
    background: #171E2B;
    color: #F5F7FC;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 520px;
    padding-top: 25px;
    padding-bottom: 40px;
}

h1, h2, h3, p, label {
    color: #F5F7FC !important;
}

/* Language Selector */

div[data-baseweb="select"] > div {
    background: #252F40;
    border: 1px solid #3B4960;
    color: white;
}

/* Calculator Body */

.calculator {
    background: #252F40;
    border: 1px solid #39475D;
    border-radius: 17px;
    padding: 19px;
    margin-top: 10px;
    box-shadow: 0 15px 35px rgba(0,0,0,0.22);
}

/* Display */

.screen {
    background: #101722;
    border: 1px solid #34445B;
    border-radius: 11px;
    min-height: 130px;
    padding: 18px;
    text-align: right;
    display: flex;
    flex-direction: column;
    justify-content: center;
    overflow-wrap: anywhere;
}

.screen-label {
    color: #91A3BA;
    font-size: 11px;
    letter-spacing: 2px;
}

.screen-expression {
    color: #AEBED3;
    font-size: 18px;
    margin-top: 12px;
    min-height: 25px;
}

.screen-result {
    color: #FFFFFF;
    font-size: 38px;
    font-weight: 700;
    margin-top: 4px;
}

/* Keypad */

.stButton > button {
    height: 65px;
    border-radius: 10px;
    border: 1px solid #45546A;
    background: #344155;
    color: #FFFFFF;
    font-size: 21px;
    font-weight: 600;
    transition: 0.15s ease;
}

.stButton > button:hover {
    background: #46566F;
    border-color: #7185A2;
    color: white;
}

/* Special Keys */

.stButton > button[kind="secondary"] {
    color: #FFFFFF;
}

/* Equal Button */

.stButton > button[kind="primary"] {
    background: #438DD0;
    border: 1px solid #438DD0;
    color: #FFFFFF;
}

.stButton > button[kind="primary"]:hover {
    background: #337BBE;
    color: white;
}

/* History */

.history-item {
    background: #252F40;
    border: 1px solid #39475D;
    border-radius: 9px;
    padding: 12px 15px;
    margin-bottom: 8px;
}

.history-expression {
    color: #AEBED3;
    font-size: 13px;
}

.history-result {
    color: #78B9EF;
    font-size: 19px;
    font-weight: 700;
    margin-top: 4px;
}

.footer {
    text-align: center;
    color: #91A3BA;
    font-size: 12px;
    padding-top: 25px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

st.markdown(
    f"""
    <h2 style="text-align:center; margin-bottom:0;">
        🧮 {html.escape(T["title"])}
    </h2>
    <p style="text-align:center; color:#AEBED3 !important;">
        {html.escape(T["subtitle"])}
    </p>
    """,
    unsafe_allow_html=True
)


# ==========================================
# CALCULATOR DISPLAY
# ==========================================

expression = html.escape(
    convert_digits(st.session_state.expression, language)
)

if st.session_state.last_result is not None:
    result_text = format(st.session_state.last_result, ".12g")
else:
    result_text = "0"

result_text = convert_digits(result_text, language)

last_expression = html.escape(
    convert_digits(st.session_state.last_expression, language)
)

if st.session_state.last_result is not None:
    expression_text = last_expression
else:
    expression_text = expression or T["ready"]

st.markdown(f"""
<div class="calculator">
    <div class="screen" dir="ltr">
        <div class="screen-label">
            {html.escape(T["display"])}
        </div>
        <div class="screen-expression">
            {expression_text}
        </div>
        <div class="screen-result">
            {html.escape(result_text)}
        </div>
    </div>
""", unsafe_allow_html=True)

if st.session_state.error:
    st.error(st.session_state.error)


# ==========================================
# REAL CALCULATOR KEYPAD
# ==========================================

keypad = [
    [T["ac"], T["delete"], "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["00", "0", ".", "="]
]

button_values = {
    T["ac"]: "AC",
    T["delete"]: "DEL",
    "=": "="
}

for row_index, row in enumerate(keypad):

    columns = st.columns(4, gap="small")

    for col_index, label in enumerate(row):

        value = button_values.get(label, label)

        # Convert visible digits only.
        # Internal calculation values remain English digits.
        button_label = convert_digits(value, language)

        with columns[col_index]:

            st.button(
                button_label,
                key=f"key_{row_index}_{col_index}",
                use_container_width=True,
                type="primary" if value == "=" else "secondary",
                on_click=press,
                args=(value,)
            )

st.markdown("</div>", unsafe_allow_html=True)


# ==========================================
# HISTORY
# ==========================================

st.write("")

with st.expander(f"📜 {T['history']}", expanded=False):

    if st.session_state.history:

        for item in st.session_state.history:

            expression_text = html.escape(
                convert_digits(item["expression"], language)
            )

            result = convert_digits(
                format(item["result"], ".12g"),
                language
            )

            st.markdown(f"""
            <div class="history-item">
                <div class="history-expression">
                    {expression_text}
                </div>
                <div class="history-result">
                    = {html.escape(result)}
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.button(
            T["clear_history"],
            key="clear_history_button",
            on_click=lambda: st.session_state.history.clear()
        )

    else:
        st.caption(T["empty"])


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="footer">
    GLOBAL CALCULATOR · PYTHON + STREAMLIT
</div>
""", unsafe_allow_html=True)
