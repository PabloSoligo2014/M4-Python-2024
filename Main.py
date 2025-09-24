#coding=utf8
#->La linea anterior habilita al uso de caracteres no ascii en los mensajes
'''
Created on 9 ago. 2019

@author: pabli
'''
"""
-->Con esto se recibe por consola!<--
import socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('127.0.0.1', 9999))
client.recv(1024)
"""
    
import sys
import threading
import time
import os

from Simulator.TlmyServer import SocketListener, send, r, handle_all_connection

if __name__ == '__main__':
    
    print("This is the name of the script: ", sys.argv[0])
    print("Number of arguments: ", len(sys.argv))
    print("The arguments are: " , str(sys.argv))
    
    #Simulador, temporalmente solo simula telemetria TITA, no
    #esta parametrizable
    
    filename = "./Resources/TITAraw_tlmy.bin"
    pktsize = 113
    
    #Enlisto todos los paquetes del satelite
    pqts = []
    f = open(filename, "rb")
    chunk = f.read(pktsize)
    while(chunk):
        pqts.append(chunk)
        chunk = f.read(pktsize)
    f.close()    
    
    
    socket_list = []
    #Creo el administrador de todas las conexiones
    adm_con = threading.Thread(
        target=handle_all_connection,
        args=(pqts, socket_list,)  # without comma you'd get a... TypeError: handle_client_connection() argument after * must be a sequence, not _socketobject
    )
    adm_con.start()
    
    #Envio a cada conexion un paquete cada x segundos y si me quedo sin
    #paquetes vuelvo a comenzar
    bind_ip     = '0.0.0.0'
    bind_port   = 9999
    
    print("Paquetes de telemetría cargados, esperando conexiones en puerto ", bind_port)
    pid = os.getpid()
    sl = SocketListener(socket_list, bind_ip, bind_port)
    sl.start()
    
    c = input('Socket escuchando, presione q para terminar...')
    while(c!='q'):
        c = input('Socket escuchando, presione q para terminar...')
    
    os.kill(pid,9)
    
        
    
    
