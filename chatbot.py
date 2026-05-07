import streamlit as st
import requests as req
import time

# ✅ URL del proxy en Hugging Face
PROXY_URL = "https://smyia-talento-tech-proxy.hf.space/chat"

# Le agregamos el nombre a la pestaña y un ícono. Esta configuración tiene que ser la primer linea de streamlit.
st.set_page_config(
    page_title="ChatBot Talento Tech",
    page_icon="8️⃣",
    layout="wide"
)

# 🎨 Estilos para los expanders del sidebar
st.markdown(
    """
    <style>
    /* Color del texto de los expanders */
    [data-testid="stSidebar"] details summary {
        color: #153244;
        font-weight: bold;
        font-size: 16px;
    }

    [data-testid="stSidebar"] details summary:hover {
        color: #34b3a0;
    }

    [data-testid="stSidebar"] details[open] > summary {
        background-color: #f0f0f0;
        border-radius: 5px;
        padding: 5px;
    }
    </style>
    """,
    unsafe_allow_html=True
)
st.markdown(
    """
    <style>
    [data-testid="stSidebar"] {
        background-color: #ffffff;
        color: white;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <style>
    [data-testid="stSidebar"] details summary {
        color: #153244;
        font-weight: bold;
        font-size: 16px;
    }

    [data-testid="stSidebar"] details summary:hover {
        color: #34b3a0;
    }

    [data-testid="stSidebar"] details[open] > summary {
        background-color: #f0f0f0;
        border-radius: 5px;
        padding: 5px;
    }

    [data-testid="stSidebar"] .stMarkdown {
        color: #1c1c1c;
        font-size: 14px;
    }

    [data-testid="stSidebar"] details[open] {
        background-color: #f9f9f9;
        border-radius: 5px;
        padding: 5px;
        margin-bottom: 8px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# 👉 Personalización visual del input del chat
st.markdown(
    """
    <style>
    textarea[aria-label="Escribí tu mensaje:"] {
        background-color: #e0f7f4 !important;
        color: #153244 !important;
        border: 2px solid #34b3a0 !important;
        border-radius: 10px !important;
        padding: 10px !important;
    }

    textarea[aria-label="Escribí tu mensaje:"]:focus {
        border: 2px solid #0077b6 !important;
        outline: none !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.image("imagen1.png", width=400)
st.title("Bienvenidos al chatBot de Talento Tech")


# ✅ Modelos actualizados
MODELOS = ['llama-3.1-8b-instant', 'llama-3.3-70b-versatile', 'openai/gpt-oss-120b']

def configurar_pagina():
    st.title("Mi chat de IA")

    st.sidebar.title("Modelos disponibles")

    elegirModelo = st.sidebar.selectbox('Elegí un Modelo', options=MODELOS, index=0)

    st.sidebar.markdown("---")

    st.sidebar.subheader("🧪 Laboratorio de Prompts - Prácticas por Categoría")

    with st.sidebar.expander("🧮 Data Analytics"):
        st.markdown("""
        💬 **Consigna:**  
        Representá la evolución de ventas mensuales con Matplotlib.  
        👉 Usá el chatbot para diseñar un prompt claro, específico y alineado con lo que necesitás lograr.  
        🤔 ¿Qué elementos del prompt creés que lo hacen más efectivo?
        """)

    with st.sidebar.expander("🌐 Desarrollo Full Stack"):
        st.markdown("""
        💬 **Consigna:**  
        Creá una API RESTful en Flask que reciba datos por POST.  
        👉 Usá el chatbot para diseñar un prompt claro, específico y alineado con lo que necesitás lograr.  
        🤔 ¿Cómo podrías ajustar tu prompt para obtener una respuesta más precisa?
        """)

    with st.sidebar.expander("🎨 UX/UI"):
        st.markdown("""
        💬 **Consigna:**  
        Justificá decisiones de diseño para una app orientada a adolescentes, con foco en accesibilidad.  
        👉 Usá el chatbot para diseñar un prompt claro, específico y alineado con lo que necesitás lograr.  
        🤔 ¿Cómo podés lograr que el chatbot entienda mejor el contexto de usuario?
        """)

    with st.sidebar.expander("🎮 Videojuegos"):
        st.markdown("""
        💬 **Consigna:**  
        Depurá un script de Unity que no permite saltar con la barra espaciadora.  
        👉 Usá el chatbot para diseñar un prompt claro, específico y alineado con lo que necesitás lograr.  
        🤔 ¿Incluiste suficiente contexto en el prompt para que la IA entienda tu problema?
        """)

    with st.sidebar.expander("🧪 Tester QA"):
        st.markdown("""
        💬 **Consigna:**  
        Generá casos de prueba funcionales para una app de login.  
        👉 Usá el chatbot para diseñar un prompt claro, específico y alineado con lo que necesitás lograr.  
        🤔 ¿Qué estructura tiene un buen prompt para pedir test cases?
        """)

    with st.sidebar.expander("💻 Front-End"):
        st.markdown("""
        💬 **Consigna:**  
        Validá el campo email de un formulario usando HTML + JavaScript.  
        👉 Usá el chatbot para diseñar un prompt claro, específico y alineado con lo que necesitás lograr.  
        🤔 ¿Cómo mejora el resultado al incluir código en el prompt?
        """)

    with st.sidebar.expander("🚀 Solidity"):
        st.markdown("""
        💬 **Consigna:**  
        Revisá un contrato inteligente en Solidity que no acepta pagos correctamente.  
        👉 Usá el chatbot para diseñar un prompt claro, específico y alineado con lo que necesitás lograr.  
        🤔 ¿Qué detalles técnicos conviene incluir para depurar con IA?
        """)

    with st.sidebar.expander("📈 Marketing Digital"):
        st.markdown("""
        💬 **Consigna:**  
        Mejorá la segmentación de un anuncio de productos ecológicos en redes sociales.  
        👉 Usá el chatbot para diseñar un prompt claro, específico y alineado con lo que necesitás lograr.  
        🤔 ¿Cómo incluir tu audiencia objetivo en el prompt mejora la respuesta?
        """)

    with st.sidebar.expander("🧠 Soft Skills"):
        st.markdown("""
        💬 **Consigna:**  
        Redactá un perfil profesional enfocado en Testing QA para colocar en tu CV o LinkedIn.  
        👉 Usá el chatbot para diseñar un prompt claro, específico y alineado con lo que necesitás lograr.  
        🤔 ¿Qué información personal deberías incluir para lograr una respuesta más auténtica?
        """)

    return elegirModelo


# ✅ Función que llama al proxy en lugar de Groq directamente
def llamar_proxy(modelo, mensaje):
    try:
        response = req.post(PROXY_URL, json={
            "mensaje": mensaje,
            "modelo": modelo
        }, timeout=30)
        return response.json()["respuesta"]
    except Exception as e:
        return f"❌ Error al conectar con el proxy: {str(e)}"


def inicializar_estado():
    if "mensajes" not in st.session_state:
        st.session_state.mensajes = []


def actualizar_historial(rol, contenido, avatar):
    st.session_state.mensajes.append({"role": rol, "content": contenido, "avatar": avatar})


def mostrar_historial():
    for mensaje in st.session_state.mensajes:
        with st.chat_message(mensaje["role"], avatar=mensaje["avatar"]):
            fondo = "#e0f7f4" if mensaje["role"] == "user" else "#153244"
            texto = "#1c1c1c" if mensaje["role"] == "user" else "#ffffff"

            st.markdown(
                f"""
                <div style='
                    background-color:{fondo};
                    color:{texto};
                    padding: 12px 16px;
                    border-radius: 12px;
                    margin-bottom: 8px;
                    box-shadow: 1px 1px 6px rgba(0,0,0,0.1);
                '>
                    {mensaje["content"]}
                </div>
                """,
                unsafe_allow_html=True
            )


def area_chat():
    contenedorDelChat = st.container(height=400, border=True)
    with contenedorDelChat:
        mostrar_historial()


def main():
    modelo = configurar_pagina()
    inicializar_estado()
    area_chat()
    mensaje = st.chat_input("Escribí tu mensaje:")

    if mensaje:
        actualizar_historial("user", mensaje, "🧑‍💻")

        # ✅ Llama al proxy, no a Groq directamente
        respuesta_completa = llamar_proxy(modelo, mensaje)

        if respuesta_completa:
            with st.chat_message("assistant"):
                st.markdown(respuesta_completa)
                actualizar_historial("assistant", respuesta_completa, "🤖")

            st.rerun()


if __name__ == "__main__":
    main()