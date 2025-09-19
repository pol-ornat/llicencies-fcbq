import streamlit as st

st.title("App de llicències FCBQ ")

# Initialize attempt counter in session state
if 'attempts' not in st.session_state:
    st.session_state['attempts'] = 0
if 'locked' not in st.session_state:
    st.session_state['locked'] = False
if 'activated' not in st.session_state:
    st.session_state['activated'] = False

if st.session_state['activated']:
    st.success("Llicències desbloquejades")
    st.stop()
else:
    password = st.text_input("Introduïu el codi:", type="password")
    if st.session_state['locked']:
        st.error("Heu arribat al màxim d'intents.")
    else:
        if st.button("Desbloquejar"):
            if password:
                # Replace 'correct_password' with your actual password
                if password == 'qt2oeytSzSPWCrMKj7':
                    st.success("Llicències desbloquejades")
                    st.session_state['attempts'] = 0
                    st.session_state['activated'] = True
                    st.stop()
                else:
                    st.session_state['attempts'] += 1
                    if st.session_state['attempts'] >= 3:
                        st.session_state['locked'] = True
                        st.error("YHeu arribat al màxim d'intents.")
                    else:
                        st.warning(f"Contrasenya incorrecta. Intents restants: {3 - st.session_state['attempts']}")
            else:
                st.warning("Introdueix la contrasenya.")
