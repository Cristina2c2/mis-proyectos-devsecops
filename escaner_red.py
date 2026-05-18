import subprocess
import sys

def verificar_servidor(ip_destino):
    print(f"[*] Verificando conexion con el servidor en la ip: {ip_destino}...")

    comando = f"ping -c 2 {ip_destino}"

    resultado = subprocess.run(comando, shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    if resultado.returncode == 0:
        print(f"[+] Exito! El servidor {ip_destino} esta ACTIVO y respondio en la red.")
    else:
        print(f"[-] ALERTA! El servidor {ip_destino} esta caido o bloqueando la conexiones.")

if __name__== "__main__":
        if len(sys.argv) > 1:
             ip_prueba = sys.argv[1]
             verificar_servidor(ip_prueba)
        else:
             print("[-] Error: No has intoducido ningun objetivo.")
             print("Uso correcto de python escaner_red.py <IP_o_PAGINA_WEB>")