import mysql.connector
import time
import os
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="sua_senha",
    database="prints_db"
)

cursor = db.cursor()

def inserir_print(nome_arquivo, caminho):
    with open(caminho, "rb") as f:
        imagem_binaria = f.read()

    sql = "INSERT INTO prints (nome, imagem) VALUES (%s, %s)"
    cursor.execute(sql, (nome_arquivo, imagem_binaria))
    db.commit()
    print(f"Print '{nome_arquivo}' salvo no banco de dados.")

class NovoArquivoHandler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory:
            nome_arquivo = os.path.basename(event.src_path)
            if nome_arquivo.lower().endswith((".png", ".jpg", ".jpeg")):
                inserir_print(nome_arquivo, event.src_path)

pasta_monitorada = "./prints"

if not os.path.exists(pasta_monitorada):
    os.makedirs(pasta_monitorada)

observer = Observer()
observer.schedule(NovoArquivoHandler(), pasta_monitorada, recursive=False)
observer.start()

print(f"Monitorando a pasta: {pasta_monitorada}")
try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    observer.stop()

observer.join()