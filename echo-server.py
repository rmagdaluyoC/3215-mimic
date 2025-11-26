import socket
from dataclasses import dataclass
import time

HOST = "127.0.0.1"
PORT = 65432

# In this example
# s is a LISTENING socket.
# conn is used to communicate with the client.

"""
===============================================================================
Site dataclass
===============================================================================
"""
@dataclass
class Site():
    name: str
    err: str
    tray_name: str
    tray_name_rows: int
    tray_name_cols: int
    status: str
    head_raised: bool
    head_lowered: bool
    head_state: str
    set_temp: float
    current_temp: float
    feedback_type: str
    package: str
    set_force: float
    piston_force: float
    tsd_feedback: bool
    comp_status: str
    tsd_gain: float
    tsd_offset: float
    active: bool

"""
===============================================================================
State Vars
===============================================================================
"""
loc = 'U'

def get_location() -> str:
    return loc
def move_to_safe() -> str:
    global loc

    loc = 'C1'
    return 'ACK'

api_calls = {
    "GET_LOCATION": get_location,
    "MOVE_TO_SAFE": move_to_safe,
}

def create_resp(cmd: str) -> bytes:
    resp = ""
    resp += cmd + "\r\n"
    return resp.encode()

def handle_req(req: bytes) -> bytes:
    resp = b''
    print(f"Rcvd: '{repr(req)}' (len: {len(req)} chars).")
    
    cmd = req.decode().strip('\r\n')

    if cmd == "MALFORMED":
        resp += "MALFORMED RESPONSE".encode()
    else:
        resp += create_resp(cmd)

    # for api_call, func in api_calls.items():
    #     if api_call in cmd:
    #         resp += f"Reply: '{func()}' \r"
    #         break

    print(f"Sent: '{repr(resp)}' (len: {len(cmd)} chars).")

    # Simulate delay.
    # time.sleep(10)

    return resp
                    
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    print(f"Server up at {HOST}:{PORT}")
    s.listen()
    conn, addr = s.accept()
    with conn:
        print(f"Connected by {addr}")
        while True:
            req = conn.recv(1024)
            if not req:
                break
            #TODO
            #Add logic here to process received data
            #instead of simply sending it back
            response = handle_req(req)
            print(repr(response))

            conn.sendall(response)
            
            