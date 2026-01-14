import fitz  # PyMuPDF
import io
from PIL import Image

def procesar_pdf_avanzado(file_stream):
    """
    Extrae texto e imágenes de un PDF para Nic Burgos.
    Retorna una lista de diccionarios con contenido por página.
    """
    doc = fitz.open(stream=file_stream.read(), filetype="pdf")
    contenido_por_pagina = []

    for page_num in range(len(doc)):
        page = doc[page_num]
        
        # 1. Extraer Texto
        texto = page.get_text()
        
        # 2. Extraer Imágenes
        imagenes_pagina = []
        for img_index, img in enumerate(page.get_images(full=True)):
            xref = img[0]
            base_image = doc.extract_image(xref)
            image_bytes = base_image["image"]
            imagenes_pagina.append(io.BytesIO(image_bytes))
            
        contenido_por_pagina.append({
            "texto": texto,
            "imagenes": imagenes_pagina
        })
    
    return contenido_por_pagina

def resumir_y_mejorar_texto(texto, porcentaje):
    if not texto or len(texto.split()) < 20: 
        return texto if texto else "Contenido no disponible."
    palabras = texto.split()
    limite = int(len(palabras) * (porcentaje / 100))
    return " ".join(palabras[:max(10, limite)]) + "..."