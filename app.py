import streamlit as st
import google.generativeai as genai
from PIL import Image

# Configuração da página
st.set_page_config(page_title="NutriGram", page_icon="📸", layout="centered")

# --- CSS (O MESMO QUE FUNCIONOU) ---
st.markdown("""
    <style>
    /* Reset e Fontes */
    @import url('https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700&display=swap');
    html, body, [class*="css"] {
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
        background-color: #FAFAFA !important;
        color: #262626;
    }
    
    #MainMenu, footer, header, .stDeployButton {visibility: hidden;}
    .stApp { margin-top: -50px; }

    /* CABEÇALHO & PERFIL */
    .insta-header { display: flex; justify-content: space-between; align-items: center; padding: 10px 0; background: white; border-bottom: 1px solid #EFEFEF; position: sticky; top: 0; z-index: 100; margin-bottom: 10px; }
    .brand-name { font-family: cursive; font-size: 40px; font-weight: 500; }
    .profile-container { background: white; padding: 0 0 15px 0; display: flex; align-items: center; }
    .story-ring { width: 80px; height: 80px; border-radius: 50%; padding: 2px; background: linear-gradient(45deg, #f09433, #e6683c, #dc2743, #cc2366, #bc1888); margin-right: 20px; }
    .profile-pic { width: 100%; height: 100%; background: white; border-radius: 50%; display: flex; justify-content: center; align-items: center; font-size: 35px; border: 3px solid white; }
    .profile-stats { display: flex; gap: 20px; text-align: center; font-size: 15px; }
    .stat-num { font-weight: 700; display: block; font-size: 18px; }

    /* --- BOTÃO FUNCIONAL (Z-INDEX HACK) --- */
    [data-testid="stFileUploader"] {
        position: relative !important;
        height: 60px !important;
        margin-top: 15px;
    }
    [data-testid="stFileUploader"] section {
        position: absolute !important;
        top: 0 !important; left: 0 !important; width: 100% !important; height: 100% !important;
        opacity: 0 !important;
        z-index: 10 !important; /* Clicável (por cima) */
        cursor: pointer !important;
    }
    [data-testid="stFileUploader"] section > div { display: none !important; }
    
    [data-testid="stFileUploader"] label[data-testid="stWidgetLabel"] {
        position: absolute !important;
        top: 0 !important; left: 0 !important; width: 100% !important; height: 100% !important;
        background: linear-gradient(90deg, #FE2C55, #FF0050);
        color: white !important; font-size: 18px !important; font-weight: 800 !important; letter-spacing: 1px;
        border-radius: 8px !important;
        display: flex !important; justify-content: center !important; align-items: center !important;
        z-index: 1 !important; /* Visual (por baixo) */
        margin: 0 !important; pointer-events: none;
    }

    /* FEED */
    .caption-box { background: white; font-size: 14px; line-height: 1.5; padding: 10px 0; }
    </style>
    """, unsafe_allow_html=True)

# --- VERIFICAÇÃO DE SEGURANÇA (DEBUG) ---
if "GOOGLE_API_KEY" not in st.secrets:
    st.error("🚨 ERRO: Chave da API não encontrada!")
    st.info("Crie uma pasta '.streamlit' e um arquivo 'secrets.toml' com sua chave.")
    st.stop()

genai.configure(api_key=st.secrets["GOOGLE_API_KEY"])

# --- LAYOUT ---
st.markdown("""
    <div class="insta-header">
        <div class="brand-name">Nutri AI</div>
        <div><svg height="24" width="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"></path></svg></div>
    </div>
    <div class="profile-container">
        <div class="story-ring"><div class="profile-pic">🥗</div></div>
        <div class="profile-stats">
            <div><span class="stat-num">254</span>posts</div>
            <div><span class="stat-num">50k</span>seguidores</div>
            <div><span class="stat-num">120</span>seguindo</div>
        </div>
    </div>
    <div style="background: white; padding-bottom: 5px; font-size: 14px;">
        <strong>Nutri AI 🤖</strong><br>
        Sua dieta no piloto automático. Clique abaixo 👇
    </div>
    """, unsafe_allow_html=True)

# UPLOADER
arquivo_foto = st.file_uploader("📸 TIRAR FOTO", type=['jpg', 'jpeg', 'png'])

st.divider()

if arquivo_foto:
    try:
        img = Image.open(arquivo_foto)
        
        # Cabeçalho do Post
        st.markdown("""
        <div style="display: flex; align-items: center; margin-bottom: 10px;">
            <div style="width: 32px; height: 32px; background: #eee; border-radius: 50%; margin-right: 10px; display:flex; justify-content:center; align-items:center;">🥗</div>
            <div style="font-weight: 600; font-size: 14px;">nutri_ai</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.image(img, use_container_width=True)
        
        # Ações
        st.markdown("""
        <div style="padding: 10px 0; display: flex; gap: 15px;">
            <svg height="24" width="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"></path></svg>
            <svg height="24" width="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"></path></svg>
        </div>
        <div style="font-weight: 600; font-size: 14px; margin-bottom: 5px;">Curtido por você</div>
        """, unsafe_allow_html=True)

        # Processamento Gemini
        model = genai.GenerativeModel('gemini-2.5-flash')
        
        prompt = """
        Você é uma nutricionista profissional. Analise o prato, calcule as calorias, pontue sobre o quão saudável 
        é o prato numa escala 0-100 (100 máximo de saudável) e dê o seu veredito!
          Legenda Instagram:
        Prato: [Nome + Emoji]
        Kcal: [Valor]
        Score: [0-100] 💚
        Veredito: [Frase curta, no máximo 3 parágrafos pois vai para o celular]
        """
        
        if not st.session_state.get('analise_feita'):
            with st.spinner("Aguarde o veredito"):
                response = model.generate_content([prompt, img])
                st.session_state['resultado'] = response.text
                st.session_state['analise_feita'] = True
        
        st.markdown(f"""
            <div class="caption-box">
                <span style="font-weight: 700; margin-right: 5px;">nutri_ai</span>
                {st.session_state['resultado'].replace(chr(10), '<br>')}
            </div>
        """, unsafe_allow_html=True)
        
        if st.button("Nova Foto (Limpar)"):
            st.session_state.clear()
            st.rerun()

    # --- AQUI ESTÁ O DETETIVE DE ERROS ---
    except Exception as e:
        st.error("🚨 Ocorreu um erro técnico:")
        st.code(f"{e}") # Isso vai mostrar o erro real na tela
        st.warning("Verifique se sua API KEY está correta no arquivo secrets.toml")