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
    # Leggi il file CSV in un DataFrame
    df = pd.read_csv(csv_path, index_col=0)  # Usa la prima colonna come indice
    
    # Crea una lista di tuple (pianeta1, pianeta2, distanza)
    distanze = []
    
    # Itera sulle righe e colonne per ottenere le distanze
    for pianeta1 in df.index:
        for pianeta2 in df.columns:
            # Aggiungi la tupla (pianeta1, pianeta2, distanza) alla lista
            distanza = df.loc[pianeta1, pianeta2]
            if pianeta1 != pianeta2:  # Escludi la distanza di un pianeta da se stesso
                distanze.append((pianeta1, pianeta2, distanza))
    
    return distanze


def extract_text_from_pdf(percorso_pdf):
    """
    Estrae il testo da un file PDF.

    :param percorso_pdf: Percorso al file PDF.
    :return: Testo estratto dal PDF.
    """
    testo_completo = ""

    # Apro il file PDF in modalità binaria
    with open(percorso_pdf, "rb") as file:
        # Creo un oggetto PdfReader per leggere il contenuto del PDF
        lettore_pdf = PyPDF2.PdfReader(file)
   
        # Itero su tutte le pagine del PDF
        for pagina in lettore_pdf.pages:
            testo_pagina = pagina.extract_text()
            if testo_pagina:
                testo_completo += testo_pagina + "\n"

    return testo_completo


def extract_text_from_pdf_v2(pdf_path):
    testo_completo = ""
    with pdfplumber.open(pdf_path) as pdf:
        for pagina in pdf.pages:
            testo_completo += pagina.extract_text() + "\n"
    return testo_completo


def estrai_testo_da_tutti_pdf(cartella_pdf):
    """
    Estrae il testo da tutti i file PDF in una cartella specificata.

    :param cartella_pdf: Percorso alla cartella contenente i file PDF.
    :return: Un dizionario con i nomi dei file e il relativo testo estratto.
    """
    testi_pdf = {}

    # Itero su tutti i file nella cartella
    for nome_file in os.listdir(cartella_pdf):
        percorso_file = os.path.join(cartella_pdf, nome_file)

        # Verifico che il file sia un PDF
        if nome_file.lower().endswith(".pdf"):
            testo = extract_text_from_pdf(percorso_file)
            testi_pdf[nome_file] = testo

    return testi_pdf


def read_html(html_path):
    with open(html_path, "r", encoding="utf-8") as file:
        soup = BeautifulSoup(file, "html.parser")
        return soup.get_text()


def salva_tutto_in_unico_file(testi_pre_processati, nome_file="testo_unificato.txt"):
    """
    Salva il testo pre-processato di tutti i documenti in un unico file .txt.
    
    :param testi_pre_processati: Dizionario contenente i testi pre-processati con i nomi dei file come chiavi.
    :param nome_file: Nome del file di output (default è "testo_unificato.txt").
    """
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