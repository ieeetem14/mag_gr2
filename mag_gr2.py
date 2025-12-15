import streamlit as st 

# --- Konfiguracja Strony ---
st.set_page_config(
    page_title="Prosty Magazyn (Streamlit)",
    layout="centered"
)

st.title("Prosty System Zarządzania Magazynem")
st.markdown("Używa list i sesji stanu Streamlit do przechowywania danych (bez zapisu do plików).")

# --- Inicjalizacja Magazynu w Sesji Stanu ---

# Sprawdzamy, czy lista 'towary' już istnieje w st.session_state.
# Jeśli nie, tworzymy ją jako pustą listę.
if 'towary' not in st.session_state:
    st.session_state['towary'] = []

# --- Funkcje Logiki Magazynu ---

def dodaj_towar(nazwa):
    """Dodaje towar do listy w sesji stanu."""
    if nazwa and nazwa.strip() not in st.session_state['towary']:
        st.session_state['towary'].append(nazwa.strip())
        st.success(f"Dodano towar: **{nazwa.strip()}**")
    elif nazwa and nazwa.strip() in st.session_state['towary']:
        st.warning(f"Towar **{nazwa.strip()}** jest już w magazynie.")
    else:
        st.error("Wprowadź poprawną nazwę towaru.")

def usun_towar(nazwa):
    """Usuwa towar z listy w sesji stanu."""
    try:
        st.session_state['towary'].remove(nazwa)
        st.success(f"Usunięto towar: **{nazwa}**")
    except ValueError:
        st.error(f"Towaru **{nazwa}** nie ma w magazynie. Nie można usunąć.")

# --- Interfejs Użytkownika (UI) ---

# Sekcja Dodawania Towaru
st.header("➕ Dodaj Towar")
with st.form("dodaj_form", clear_on_submit=True):
    nowy_towar = st.text_input("Nazwa Towaru do dodania", key="input_dodaj")
    submitted_dodaj = st.form_submit_button("Dodaj do Magazynu")
    if submitted_dodaj:
        dodaj_towar(nowy_towar)

st.divider()

# Sekcja Usuwania Towaru
st.header("➖ Usuń Towar")

# Używamy st.selectbox, który działa jak prosty mechanizm usuwania
# poprzez wybranie elementu z listy.
if st.session_state['towary']:
    # Tworzenie listy opcji do usunięcia
    towar_do_usunięcia = st.selectbox(
        "Wybierz towar do usunięcia",
        options=st.session_state['towary'],
        key="select_usun"
    )

    if st.button("Usuń Wybrany Towar"):
        usun_towar(towar_do_usunięcia)
else:
    st.info("Magazyn jest pusty. Nie ma czego usuwać.")

st.divider()

# --- Wyświetlanie Stanu Magazynu ---
st.header("📋 Aktualny Stan Magazynu")

if st.session_state['towary']:
    st.write(f"**Liczba unikalnych towarów:** {len(st.session_state['towary'])}")
    
    # Wyświetlanie listy w formie uporządkowanej
    lista_do_wyswietlenia = "\n".join([f"* {t}" for t in st.session_state['towary']])
    st.markdown(lista_do_wyswietlenia)
    
else:
    st.info("Magazyn jest obecnie pusty.")

# Stopka
st.markdown("---")
st.caption("Prosty magazyn Streamlit - stan przechowywany w pamięci.")
