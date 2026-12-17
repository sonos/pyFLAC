"""Lossless streaming at common speech sample rates."""
import unittest

import numpy as np

from pyflac import StreamDecoder, StreamEncoder


class StreamRoundTripTest(unittest.TestCase):
    def test_pcm16(self):
        for rate in (8000, 16000):
            for ms in (20, 100, 1000):
                with self.subTest(rate=rate, block_ms=ms):
                    pcm = np.random.default_rng(42).integers(
                        -32768, 32768, size=rate * 2 + 17, dtype=np.int16
                    )
                    encoded, decoded = [], []
                    encoder = StreamEncoder(
                        sample_rate=rate,
                        write_callback=lambda data, *args: encoded.append(bytes(data)),
                    )
                    step = rate * ms // 1000
                    for start in range(0, len(pcm), step):
                        encoder.process(pcm[start:start + step])
                    self.assertTrue(encoder.finish())
                    decoder = StreamDecoder(
                        write_callback=lambda data, *args: decoded.append(data.copy())
                    )
                    decoder.process(b"".join(encoded))
                    decoder.finish()
                    np.testing.assert_array_equal(np.concatenate(decoded).ravel(), pcm)
