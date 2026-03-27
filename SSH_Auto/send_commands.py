from paramiko import SSHClient as ssc
from paramiko import AutoAddPolicy as addpo
from paramiko import Transport as tpp
import logging
from time import sleep as sl
from datetime import datetime as dt


        
logging.basicConfig(
    filename="log.txt",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)



class Huawei:
    def __init__(self,server,username,password):
        self.server = server
        self.username = username
        self.password = password

        self.sc = self.ssh_conn()
        self.cli = self.sc.invoke_shell()
        self.cli.send("screen-length 0 temp\n")
        sl(5)
        
        #print(self.cli.recv(99999).decode())
        

    def ssh_conn(self):
        sc = ssc()
        sc.load_system_host_keys()
        sc.set_missing_host_key_policy(addpo())
        try:
            sc.connect(hostname=self.server, username=self.username, password=self.password,allow_agent=False,key_filename=None,look_for_keys=False)

        #print("SSH Connected!")
            print(f"\n=== SSH Connected to {self.server} ===")
            logging.info(f"{self.server} | CONNETED SSH")
        except Exception as e:
            print(f"\n=== Error connecting {self.server} : {e} ===")
            logging.info(f"{self.server} | ERROR SSH: {e}")
        return sc
    
    def commands(self):
        
        with open("commands.txt") as f:
            for i in f:
                self.cli.send(f"{i}\n")
                sl(.5)
            recv_data = self.cli.recv(99999).decode()
            #print(recv_data)
            print(f"\n=== Configurations sent successfully to {self.server} ===")
            logging.info(f"{self.server} | Configurations sent successfully : /n{recv_data}")


    def close_sess(self):
        self.sc.close()
        

def read_ip_list(file_name):
    with open(file_name) as f:
        return [line.strip() for line in f if line.strip()]
def main():
    ip_list = read_ip_list("IP_list.txt")

    for server in ip_list:
        print(f"\n=== Connecting to {server} ===")
        logging.info(f"{server} | CONNETING SSH")
        try:
            datacom = Huawei(server, username, password)
            datacom.commands()
            sl(5)
            datacom.close_sess()

        except Exception as e:
            print(f"[ERROR] Failed on {server}: {e}")
            logging.info(f"{server} | Failure: {e}")

#server = input("Enter Device IP to send SNMP configurations: ")
username = "use_your_username"
password = "use_your_password"

if __name__ == "__main__":
    main()