import os
import fitz
import chromadb
from sentence_transformers import SentenceTransformer

# Speicherorte
basis_ordner = os.path.dirname(os.path.abspath(__file__))
datenbank_pfad = os.path.join(basis_ordner, "datenbank")
dokumenten_ordner = os.path.join(basis_ordner, "Quellen")

# Embedding-Modell laden
modell = SentenceTransformer("all-MiniLM-L6-v2")

# Datenbank öffnen
client = chromadb.PersistentClient(path=datenbank_pfad)

sammlung = client.get_or_create_collection(
    name="uni_texte"
)

# Alte Einträge löschen (für den Neuaufbau)
try:
    alle = sammlung.get()
    if alle["ids"]:
        sammlung.delete(ids=alle["ids"])
except:
    pass

groesse = 800

for datei in os.listdir(dokumenten_ordner):

    if not datei.lower().endswith(".pdf"):
        continue

    pfad = os.path.join(dokumenten_ordner, datei)

    print(f"Lese {datei}...")

    pdf = fitz.open(pfad)

    gesamter_text = ""

    for seite in pdf:
        gesamter_text += seite.get_text()

    abschnitte = []

    for i in range(0, len(gesamter_text), groesse):
        abschnitte.append(
            gesamter_text[i:i+groesse]
        )

    embeddings = modell.encode(abschnitte)

    for nummer, abschnitt in enumerate(abschnitte):

        sammlung.add(
            ids=[f"{datei}_{nummer}"],
            documents=[abschnitt],
            embeddings=[embeddings[nummer].tolist()],
            metadatas=[{"datei": datei}]
        )

    print(f"{datei} gespeichert.")

print("\nAlle PDFs wurden erfolgreich eingelesen.")