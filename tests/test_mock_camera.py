import socket
import threading
import unittest

from tools.mock_camera import MockCamera
from tools.protocol import inspect_once


class MockCameraTests(unittest.TestCase):
    def start_server(self, **kwargs):
        server = MockCamera(("127.0.0.1", 0), **kwargs)
        thread = threading.Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01}, daemon=True)
        thread.start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        return server.server_address

    def test_sequence_and_repeated_connections(self):
        frames = (b"b;1;", b"w;1;", b"b;0;", b"w;0;")
        address = self.start_server(responses=frames)
        for frame, expected in zip(frames + frames, ("b", "w", "n", "n") * 2):
            self.assertEqual(inspect_once(*address), (frame, expected))

    def test_fragmented_tcp_frame(self):
        address = self.start_server(responses=(b"w;1;",), fragment=True)
        self.assertEqual(inspect_once(*address), (b"w;1;", "w"))

    def test_wrong_trigger_produces_no_result(self):
        address = self.start_server()
        with socket.create_connection(address, timeout=1) as connection:
            connection.sendall(b"K")
            self.assertEqual(connection.recv(4), b"")

    def test_timeout_is_a_communication_failure(self):
        address = self.start_server(delay=0.2)
        with self.assertRaises(TimeoutError):
            inspect_once(*address, timeout=0.03)

    def test_reject_invalid_server_configuration(self):
        for kwargs in [{"responses": ()}, {"responses": (b"???;",)}, {"delay": -1}]:
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                MockCamera(("127.0.0.1", 0), **kwargs)
