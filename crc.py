def XOR(cur_value,gen_poly):
    for j in range(1,len(gen_poly)):
        cur_value[j]='0' if cur_value[j]==gen_poly[j] else '1'

def crc(data,gen_poly):
    n=len(gen_poly)
    cur_value=list(data[:n])
    i=n
    while i<len(data):
        if cur_value[0]=='1':
            XOR(cur_value,gen_poly)
        for j in range(n-1):
            cur_value[j]=cur_value[j+1]
        cur_value[n-1]=data[i]
        i=i+1
    if cur_value[0] == '1':
        XOR(cur_value, gen_poly)
    return ''.join(cur_value[1:])

def receiver(gen_poly):
    data=input("Enter received data: ")
    print("\nData received ",data)
    remainder=crc(data,gen_poly)
    if '1' in remainder:
        print("\nError detected")
    else:
        print("\nNo error detected")

data=input("\nEnter data to be transmitted: ")
gen_poly=input("\nEnter the generating polynomial: ")
data_length=len(data)
n=len(gen_poly)
padded_data = data + '0' * (n - 1)
print("Data padded with n-1 zeros:", padded_data)

check_value = crc(padded_data, gen_poly)
print("\nCRC or Check value is:", check_value)
final_data = data + check_value
print("Final data to be sent:", final_data)
receiver(gen_poly)