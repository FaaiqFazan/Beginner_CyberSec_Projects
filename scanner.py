import socket

target_ip=input("Enter the IP address to scan:")

start_port=int(input("starting port:"))

end_port=int(input("ending port:"))

print(f"scanning from port {start_port} to port {end_port}")



for port in range(start_port,end_port+1):
    sock=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    sock.settimeout(0.5)
    result=sock.connect_ex((target_ip,port))
    if result==0:
        print (f"succesfully connected to port {port}")
    else:
        print (f"connection was unsuccessful to port {port}")
    sock.close()

print ("scan finished")