from datetime import datetime
from pathlib import Path

#arquivo de registros

ARQUIVO_LOG = Path(__file__).parent / "registros.txt"

def registrar_entrada():
    print("\n ================")
    print("KEYLOGGER DE ESTUDO")
    print("\n ================")
    print("registro de entrada simulado")
    print("digite 'sair' para encerrar \n")
    
    while True:
    
          entrada = input("digite a informação:")
          
          if entrada.lower() == "sair":
             print ("\n encerrando ...")
             break
           
          horario = datetime.now().strftime (
             "%d/%m/%Y  %S:%M:%S"
          )
         
          with ARQUIVO_LOG.open(
             "a", encoding="utf-8"
          ) as arquivo:
         
             arquivo.write(
                f"[{horario}] entrada: {entrada} \n"
             )
          print("[OK] entrada registrada")
         
if __name__ == "__main__":
   registrar_entrada()
