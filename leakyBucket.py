import random
import time

NOF_PACKETS=10

def arand(a):
    rn=random.randint(0,9)%a
    return 1 if rn==0 else rn

packet_sz=[]

for i in range(NOF_PACKETS):
    packet_sz.append(arand(6)*10)

for i in range(NOF_PACKETS):
    print("\npacket[",i,"]: ",packet_sz[i]," bytes")

o_rate=int(input("Enter output rate: "))
b_size=int(input("Enter bucket size: "))
p_wait=0

for i in range(NOF_PACKETS):
    if packet_sz[i]+p_wait>b_size:
        if packet_sz[i]>b_size:
            print("\nIncoming packet size (",packet_sz[i]," bytes) is greater than bucket capacity (",b_size," bytes) - PACKET REJECTED")
        else:
            print("\nBucket capacity exceeded - PACKET REJECTED")
    else:
        p_wait=p_wait+packet_sz[i]
        print("\nIncoming packet size: ",packet_sz[i])
        print("\nBytes remaining to transmit: ",p_wait)
        p_time=arand(4)*10
        print("\nTime left for transmission: ",p_time," units")
        for clk in range(10,p_time+1,10):
            time.sleep(1)
            if p_wait>0:
                if p_wait<=o_rate:
                    op=p_wait
                    p_wait=0
                else:
                    op=o_rate
                    p_wait=p_wait-o_rate
                print("\nPacket of size ",op," transmitted")
                print("\nBytes remaining to transmit: ",p_wait)
            else:
                print("Time left for transmission: ",p_time-clk)
                print("No packets to transmit")