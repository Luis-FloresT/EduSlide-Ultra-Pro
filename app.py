import streamlit as st
import io
from pptx import Presentation
from pptx.util import Inches, Pt # Importación de unidades
from pptx.dml.color import RGBColor # <--- ESTA ERA LA LÍNEA QUE FALTABA

# Importación de tus módulos locales
try:
    from investigacion import buscar_web_avanzada
    from diseno import embellecer_presentacion
    from utilitarios import procesar_pdf_avanzado, resumir_y_mejorar_texto
except ImportError as e:
    st.error(f"Error de módulos: {e}")

st.set_page_config(page_title="EduSlide Ultra Pro - Luis Flores", layout="wide")

# --- PANEL DE CONFIGURACIÓN ---
st.sidebar.title("🛠️ Configuración de IA")
st.sidebar.markdown(f"**Estudiante:** Luis Flores\n**Beneficiario:** Nic Burgos")
st.sidebar.divider()

activar_resumen = st.sidebar.toggle("Activar Síntesis Lógica (Resumen)", value=True)
nivel_resumen = st.sidebar.slider("Nivel de Resumen (%)", 20, 100, 75) if activar_resumen else 100

fuente_investigacion = st.sidebar.selectbox(
    "Fuente de Investigación Externa:",
    ["Wikipedia (Académico)", "Web General", "Noticias (Actualidad)", "Artículos Académicos (.edu/.org)"]
)
estilo = st.sidebar.selectbox("Estilo Visual", ["Azul ULEAM", "Gris Académico", "Oscuro Pro"])

# --- INTERFAZ PRINCIPAL ---
st.title("🏛️ EduSlide Ultra Pro")
st.write(f"Proyecto de Vinculación - Supervisor: Ing. García Vélez Walter Colón")
st.divider()

col1, col2 = st.columns(2)
with col1:
    file = st.file_uploader("Cargar Material (PDF/PPTX)", type=["pdf", "pptx"])
with col2:
    tema = st.text_input("Tema de investigación para la diapositiva final:")

if file and st.button("🚀 TRANSFORMAR Y OPTIMIZAR"):
    with st.status("Ejecutando lógica de arquitectura modular...", expanded=True):
        col_map = {"Azul ULEAM": (0, 45, 114), "Gris Académico": (80, 80, 80), "Oscuro Pro": (20, 20, 20)}
        bg, txt = col_map[estilo], (255, 255, 255)
        
        # Procesamiento de Archivos
        if file.name.endswith(".pdf"):
            paginas = procesar_pdf_avanzado(file)
            prs = Presentation()
            for p in paginas:
                slide = prs.slides.add_slide(prs.slide_layouts[5])
                texto_final = resumir_y_mejorar_texto(p["texto"], nivel_resumen) if activar_resumen else p["texto"]
                
                tb = slide.shapes.add_textbox(Inches(0.5), Inches(1), Inches(5), Inches(5))
                tb.text_frame.word_wrap = True
                tb.text_frame.text = texto_final
                
                if p["imagenes"]:
                    slide.shapes.add_picture(p["imagenes"][0], Inches(6), Inches(1.5), width=Inches(3.5))
        else:
            prs = Presentation(file)
            for slide in prs.slides:
                for shape in slide.shapes:
                    if hasattr(shape, "text_frame") and activar_resumen:
                        for p in shape.text_frame.paragraphs:
                            p.text = resumir_y_mejorar_texto(p.text, nivel_resumen)
        
        # Aplicar diseño (Módulo diseno.py)
        embellecer_presentacion(prs, bg, txt, "Arial")
        
        # Enriquecimiento Web (Módulo investigacion.py)
        if tema:
            info_web = buscar_web_avanzada(tema, fuente_investigacion)
            slide_web = prs.slides.add_slide(prs.slide_layouts[5])
            slide_web.background.fill.solid()
            # AQUÍ YA NO DARÁ ERROR DE RGBColor
            slide_web.background.fill.fore_color.rgb = RGBColor(*bg)
            
            tb = slide_web.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(6.5))
            tf = tb.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.text = info_web
            p.font.color.rgb = RGBColor(*txt)
            p.font.size = Pt(14)

    st.balloons()
    output = io.BytesIO()
    prs.save(output)
    
    nombre_salida = f"EduSlide_Pro_{file.name.rsplit('.', 1)[0]}.pptx"
    st.download_button("📥 Descargar Resultado Finalizado", output.getvalue(), nombre_salida)