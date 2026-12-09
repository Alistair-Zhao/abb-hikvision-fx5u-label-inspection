"""Four-byte label protocol client; no robot control commands."""

import argparse
import socket

FRAMES = {b"b;1;": "b", b"w;1;": "w", b"b;0;": "n", b"w;0;": "n"}


def parse_frame(frame: bytes) -> str:
    """Accept only a complete, explicitly defined four-byte frame."""
    try:
        return FRAMES[frame]
    except KeyError as exc:
        raise ValueError(f"Unexpected camera frame: {frame!r}") from exc


def read_exact(connection: socket.socket, length: int = 4) -> bytes:
    data = bytearray()
    while len(data) < length:
        chunk = connection.recv(length - len(data))
        if not chunk:
            raise EOFError("Camera disconnected before the complete frame arrived")
        data.extend(chunk)
    return bytes(data)


def inspect_once(host: str, port: int = 8192, timeout: float = 2.0) -> tuple[bytes, str]:
    with socket.create_connection((host, port), timeout=timeout) as connection:
        connection.settimeout(timeout)
        connection.sendall(b"k")
        frame = read_exact(connection)
        return frame, parse_frame(frame)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8192)
    parser.add_argument("--timeout", type=float, default=2.0)
    args = parser.parse_args()
    frame, result = inspect_once(args.host, args.port, args.timeout)
    print(f"frame={frame.decode('ascii')!r}, result={result!r}")


if __name__ == "__main__":
    main()
