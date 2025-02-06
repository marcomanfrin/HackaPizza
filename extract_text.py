import PyPDF2
import pdfplumber
import pandas as pd
from bs4 import BeautifulSoup
import os


def read_csv(csv_path):
    df = pd.read_csv(csv_path)

    df['testo_unificato'] = df.apply(lambda row: ' '.join(row.values.astype(str)), axis=1)
    return df['testo_unificato'].tolist()


def read_csv_with_distances(csv_path):
    df = pd.read_csv(csv_path, index_col=0)  # Use the first column as index

    distanze = []

    for planet1 in df.index:
        for planet2 in df.columns:
            # Aggiungi la tupla (pianeta1, pianeta2, distanza) alla lista
            distance = df.loc[planet1, planet2]
            if planet1 != planet2:  # Escludi la distanza di un pianeta da se stesso
                distanze.append((planet1, planet2, distance))

    return distance


def extract_text_from_pdf(percorso_pdf):
    
    text = ""

    with open(percorso_pdf, "rb") as file:
        lettore_pdf = PyPDF2.PdfReader(file)

        for pagina in lettore_pdf.pages:
            page_text = pagina.extract_text()
            if page_text:
                text += page_text + "\n"

    return text


def extract_text_from_pdf_v2(pdf_path):
    testo_completo = ""
    with pdfplumber.open(pdf_path) as pdf:
        for pagina in pdf.pages:
            testo_completo += pagina.extract_text() + "\n"
    return testo_completo


def estrai_testo_da_tutti_pdf(cartella_pdf):
    
    pdf_texts = {}

    # Itero su tutti i file nella cartella
    for file_name in os.listdir(cartella_pdf):
        percorso_file = os.path.join(cartella_pdf, file_name)

        # Verifico che il file sia un PDF
        if file_name.lower().endswith(".pdf"):
            text = extract_text_from_pdf(percorso_file)
            pdf_texts[file_name] = text

    return pdf_texts


def read_html(html_path):
    with open(html_path, "r", encoding="utf-8") as file:
        soup = BeautifulSoup(file, "html.parser")
        return soup.get_text()


def salva_tutto_in_unico_file(testi_pre_processati, nome_file="testo_unificato.txt"):
    with open(nome_file, 'w', encoding='utf-8') as f:
        for nome_file, testo in testi_pre_processati.items():
            f.write(f"--- Inizio documento: {nome_file} ---\n")
            f.write(str(testo))  # Convertiamo testo in stringa nel caso fosse un altro tipo di dato
            f.write("\n\n")

    print(f"Testo salvato in {nome_file}")


testo_manuale_di_cucina = extract_text_from_pdf_v2("documents/Manuale di Cucina.pdf")
testo_codice_galattico = extract_text_from_pdf_v2("documents/Codice Galattico.pdf")

testo_blog_etere_del_gusto = read_html("documents/blog_etere_del_gusto.html")
testo_blog_sapore_del_dune = read_html("documents/blog_sapore_del_dune.html")

testo_distanze = read_csv("documents/Distanze.csv")
distanze_pianeti = read_csv_with_distances("documents/Distanze.csv")
cartella = "documents/menu"  
testi_da_pdf = estrai_testo_da_tutti_pdf(cartella)

testi_pre_processati = {
    "manuale di cucina": testo_manuale_di_cucina,
    "codice galattico": testo_codice_galattico,
    "blog etere del gusto": testo_blog_etere_del_gusto,
    "blog sapore delle dune": testo_blog_sapore_del_dune,
    "menu": testi_da_pdf
}

salva_tutto_in_unico_file(testi_pre_processati)
