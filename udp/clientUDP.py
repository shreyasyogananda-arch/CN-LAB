from socket import *
address="127.0.0.1"
port=12000

clientSocket=socket(AF_INET,SOCK_DGRAM)

sentence=input("\nEnter file name: ")
clientSocket.sendto(bytes(sentence,"utf-8"),(address,port))
filecontents, serverAddress = clientSocket.recvfrom(2048)
print("\nReply from Server:")
print(filecontents.decode("utf-8"))
clientSocket.close()