'''
Created on 18 jul. 2019

@author: psoligo
'''

import sys
import socket
import threading
import time
import os
import random


r = threading.RLock()

class SocketListener(threading.Thread):
    
    def __init__(self, socketlist, bind_ip, bind_port):
        self.__socketlist   = socketlist
        self.__bind_ip      = bind_ip
        self.__bind_port    = bind_port
        super(SocketListener, self).__init__()
    
    def run(self):
        socket_list      = self.__socketlist
        bind_ip         = self.__bind_ip
        bind_port       = self.__bind_port
        server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server.bind((bind_ip, bind_port))
        #server.settimeout(10)
        server.listen(10)  # max backlog of connections
        while True:
            try:
                client_sock, address = server.accept()
                print('Conexion aceptada de {}:{}'.format(address[0], address[1]))
                
                r.acquire()
                try:
                    socket_list.append(client_sock)
                finally:
                    r.release()
                
            except socket.timeout as exto:
                print("Timeout de conexiones...", exto)
            except Exception as ex:
                print("Excepcion desconocida", ex)
                
                
def send(pqt, socket_list):
    deletesocketlist = []
    
    for socket in socket_list:
        try:
            print("Enviando paquete...")
            socket.send(pqt)
        except Exception as ex:
            deletesocketlist.append(socket)
            print("Conexion finalizada", type(ex))
            
    for socket in deletesocketlist:
        socket_list.remove(socket)
    

def handle_all_connection(pqts, socket_list):
    i = 0
    
    
    while(1):
        
        pqt = pqts[i]
                
        print("Sockets en lista", len(socket_list))
        r.acquire()
        try:
            
            send(pqt, socket_list)
        finally:
            r.release()
            
            
        i = i + 1
        if i>= len(pqts):
            i = 0
        
        time.sleep(7)
        


    
        
