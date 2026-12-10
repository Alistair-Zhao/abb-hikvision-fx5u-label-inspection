"""A TCP protocol simulator, not a computer vision implementation."""

import argparse
import itertools
import socketserver
import threading
import time

from tools.protocol import parse_frame


class MockCamera(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True

    def __init__(self, address, responses=(b"b;1;",), delay=0.0, fragment=False):
        responses = tuple(responses)
        if not responses:
            raise ValueError("At least one response is required")
        for frame in responses:
            parse_frame(frame)
        if delay < 0:
            raise ValueError("Delay cannot be negative")
        self.responses = itertools.cycle(responses)
        self.response_lock = threading.Lock()
        self.delay = delay
        self.fragment = fragment
        super().__init__(address, CameraHandler)


class CameraHandler(socketserver.BaseRequestHandler):
    def handle(self):
        self.request.settimeout(2.0)
        try:
            if self.request.recv(1) != b"k":
                return
            with self.server.response_lock:
                frame = next(self.server.responses)
            if self.server.delay:
                time.sleep(self.server.delay)
            if self.server.fragment:
                self.request.sendall(frame[:1])
                time.sleep(0.02)
                self.request.sendall(frame[1:])
            else:
                self.request.sendall(frame)
        except (OSError, TimeoutError):
            return


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8192)
    parser.add_argument("--responses", default="b;1;")
    parser.add_argument("--delay", type=float, default=0.0)
    parser.add_argument("--fragment", action="store_true")
    args = parser.parse_args()
    frames = tuple(part.encode("ascii") for part in args.responses.split(","))
    with MockCamera((args.host, args.port), frames, args.delay, args.fragment) as server:
        print(f"Mock camera on {server.server_address}; trigger='k'; Ctrl+C to stop")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
