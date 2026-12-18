# -*- coding: utf-8 -*-

# ------------------------------------------------------------------------------
#
#  pyFLAC 24-bit test suite
#
#  Copyright (c) 2020-2024, Sonos, Inc.
#  All rights reserved.
#
# ------------------------------------------------------------------------------

import pathlib
import tempfile
import unittest

import numpy as np
import soundfile as sf
from pyflac import (
    EncoderProcessException,
    FileDecoder,
    FileEncoder,
    OneShotDecoder,
    StreamDecoder,
    StreamEncoder,
)

SAMPLE_RATE = 48000
INT24_MIN = -2 ** 23
INT24_MAX = 2 ** 23 - 1


def make_samples(channels):
    """ Full range 24-bit noise, including the extreme values and the lowest bits """
    rng = np.random.RandomState(0)
    samples = rng.randint(INT24_MIN, INT24_MAX + 1, size=(10000, channels)).astype(np.int32)
    samples[:5] = np.array([[INT24_MIN], [INT24_MAX], [-1], [0], [1]])
    return samples


class Test24Bit(unittest.TestCase):
    """
    Test that 24-bit audio is preserved exactly
    """
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self.path = pathlib.Path(self.temp_dir.name)
        self.blocks = []

    def _decoded(self, audio, sample_rate, num_channels, num_samples):
        self.blocks.append(audio)

    def _encode(self, samples, **kwargs):
        encoded = []
        encoder = StreamEncoder(
            sample_rate=SAMPLE_RATE,
            write_callback=lambda buffer, *_: encoded.append(buffer),
            verify=True,
            **kwargs
        )
        encoder.process(samples)
        encoder.finish()
        return encoded

    def test_stream_round_trip(self):
        """ Test the stream encoder and decoder """
        for channels in (1, 2):
            with self.subTest(channels=channels):
                self.blocks = []
                samples = make_samples(channels)
                decoder = StreamDecoder(write_callback=self._decoded)
                for buffer in self._encode(samples, bits_per_sample=24):
                    decoder.process(buffer)
                decoder.finish()
                output = np.concatenate(self.blocks)
                self.assertEqual(output.dtype, np.int32)
                np.testing.assert_array_equal(output, samples)

    def test_one_shot_decoder(self):
        """ Test the one-shot decoder """
        samples = make_samples(2)
        OneShotDecoder(
            write_callback=self._decoded,
            buffer=b''.join(self._encode(samples, bits_per_sample=24))
        )
        np.testing.assert_array_equal(np.concatenate(self.blocks), samples)

    def test_file_round_trip(self):
        """ Test the file encoder and decoder against libsndfile """
        for channels in (1, 2):
            with self.subTest(channels=channels):
                samples = make_samples(channels) << 8
                wav = self.path / f'input{channels}.wav'
                flac = self.path / f'encoded{channels}.flac'
                output = self.path / f'output{channels}.wav'
                sf.write(str(wav), samples, SAMPLE_RATE, subtype='PCM_24')

                FileEncoder(input_file=wav, output_file=flac, verify=True).process()
                self.assertEqual(sf.info(str(flac)).subtype, 'PCM_24')
                encoded, _ = sf.read(str(flac), dtype='int32', always_2d=True)
                np.testing.assert_array_equal(encoded, samples)

                FileDecoder(input_file=flac, output_file=output).process()
                self.assertEqual(sf.info(str(output)).subtype, 'PCM_24')
                decoded, _ = sf.read(str(output), dtype='int32', always_2d=True)
                np.testing.assert_array_equal(decoded, samples)

    def test_invalid_bits_per_sample(self):
        """ Test that an unsupported bit depth raises an error """
        with self.assertRaises(ValueError):
            self._encode(make_samples(1), bits_per_sample=20)

    def test_out_of_range_samples(self):
        """ Test that samples outside of the 24-bit range raise an error """
        samples = np.full((10000, 1), INT24_MAX + 1, dtype=np.int32)
        with self.assertRaises(EncoderProcessException):
            self._encode(samples, bits_per_sample=24)


if __name__ == '__main__':
    unittest.main(failfast=True)
