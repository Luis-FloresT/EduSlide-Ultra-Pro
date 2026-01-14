import wikipedia
from duckduckgo_search import DDGS

wikipedia.set_lang("es")

def buscar_web_avanzada(tema, fuente):
    """
    Motor de búsqueda con filtros específicos por tipo de fuente.
    """
    if "Wikipedia" in fuente:
        try: return f"📚 FUENTE ENCICLOPÉDICA:\n\n" + wikipedia.summary(tema, sentences=4)
        except: return "Información académica de Wikipedia no disponible."
    
    with DDGS() as ddgs:
        # Ajustamos los parámetros de búsqueda según la fuente elegida
        if "Académico" in fuente:
            query = f"{tema} filetype:pdf site:edu OR site:org"
            label = "🎓 ARTÍCULOS Y RECURSOS ACADÉMICOS"
        elif "Noticias" in fuente:
            query = f"{tema} news"
            label = "📰 ACTUALIDAD Y NOTICIAS"
        else:
            query = tema
            label = "🌐 WEB GENERAL"

        try:
            results = [r for r in ddgs.text(query, max_results=3)]
            cuerpo = "\n".join([f"• {r['title']}: {r['body']}" for r in results])
            return f"{label}:\n\n{cuerpo}"
        except:
            return f"Error al conectar con la fuente: {fuente}"