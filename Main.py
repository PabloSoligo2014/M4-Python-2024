#coding=utf8
#->La linea anterior habilita al uso de caracteres no ascii en los mensajes
'''
Created on 9 ago. 2019

@author: pabli
'''
import struct

if __name__ == '__main__':
    
    #->Binarios...
    nlist = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16, 17, 18, 19]
    bts = bytes()
    for n in nlist:
        print(struct.pack('@i', n))
        bts += struct.pack('@i', n)
    print(bts)
    print(len(bts))
    print(struct.unpack('@i', bts[0:4]))
    print(struct.unpack('@i', bts[4:8]))
    print(struct.unpack('@i', bts[8:12]))
    print(struct.unpack('@i', bts[12:16]))
    print(struct.unpack('@i', bts[16:20]))
    print(struct.unpack('@i', bts[20:24]))
    print(struct.unpack('@i', bts[24:28]))
    print(struct.unpack('@i', bts[28:32]))
    print(struct.unpack('@i', bts[32:36]))
    


