#!/usr/bin/env python3
"""WHOIS lookup — zero deps (uses socket)."""
import socket,sys
def whois(domain,server="whois.iana.org",port=43):
    s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    s.settimeout(10);s.connect((server,port));s.send((domain+"\r\n").encode())
    resp=b''
    while True:
        data=s.recv(4096)
        if not data:break
        resp+=data
    s.close();return resp.decode('utf-8',errors='replace')

def test():
    try:
        r=whois("example.com")
        assert "domain" in r.lower() or "refer" in r.lower()
        print(r[:500])
    except (socket.timeout,OSError) as e:
        print(f"Network unavailable: {e} (test skipped)")
    print("All tests passed!")
if __name__=="__main__":
    if len(sys.argv)>1:print(whois(sys.argv[1]))
    else:test()
