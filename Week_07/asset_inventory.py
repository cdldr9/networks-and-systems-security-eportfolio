"""Verify headers and listener state for a service created by this script."""
import errno
import http.client
import ipaddress
import json
import socket
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path


class TrainingHandler(BaseHTTPRequestHandler):
    def do_HEAD(self):
        self.send_response_only(200)
        self.send_header("Content-Type", "text/plain")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()


def main():
    fixture_path = Path(__file__).resolve().parent / "evidence" / "registry_fixture.json"
    fixture = json.loads(fixture_path.read_text())
    assert ipaddress.ip_address(fixture["resolved_ipv4"]) in ipaddress.ip_network("192.0.2.0/24")
    assert fixture["rdap"]["objectClassName"] == "domain"
    print("Fixture registration organisation:", fixture["rdap"]["registrar_name"])
    print("Fixture IP attribution organisation:", fixture["ip_attribution"]["organisation"])
    print("Fixture IPv4:", fixture["resolved_ipv4"])

    with HTTPServer(("127.0.0.1", 0), TrainingHandler) as server:
        host, port = server.server_address
        thread = threading.Thread(target=server.serve_forever)
        thread.start()
        try:
            client = http.client.HTTPConnection(host, port, timeout=2)
            try:
                client.request("HEAD", "/")
                response = client.getresponse()
                assert response.status == 200
                assert response.getheader("Content-Type") == "text/plain"
                assert response.getheader("Server") is None
                print("PASS owned HTTP service reached on loopback:", response.status, response.getheader("Content-Type"))
                print("PASS Server header absent, expected service verified from the local source")
            finally:
                client.close()
        finally:
            server.shutdown()
            thread.join()

    with socket.socket() as check:
        check.settimeout(2)
        outcome = check.connect_ex((host, port))
    assert outcome == errno.ECONNREFUSED
    print("PASS same loopback listener refused connections after shutdown")


if __name__ == "__main__":
    main()
