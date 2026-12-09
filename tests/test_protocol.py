import socket
import unittest

from tools.protocol import parse_frame, read_exact


class ProtocolTests(unittest.TestCase):
    def test_all_defined_results(self):
        for frame, expected in [(b"b;1;", "b"), (b"w;1;", "w"), (b"b;0;", "n"), (b"w;0;", "n")]:
            with self.subTest(frame=frame):
                self.assertEqual(parse_frame(frame), expected)

    def test_invalid_results_are_not_material_ng(self):
        for frame in [b"", b"b", b"w;1", b"B;1;", b"b;2;", b"n;0;", b"b;1;\r\n", b"????"]:
            with self.subTest(frame=frame), self.assertRaises(ValueError):
                parse_frame(frame)

    def test_early_disconnect(self):
        reader, writer = socket.socketpair()
        try:
            writer.sendall(b"b;")
            writer.close()
            with self.assertRaises(EOFError):
                read_exact(reader)
        finally:
            reader.close()
            writer.close()
