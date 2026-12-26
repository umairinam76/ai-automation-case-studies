"""Recompute BookVoice paired timings and test audio framing with synthetic data.
Python 3.10+. Offline. Pass an optional path to the original measurement CSV.
Source: https://github.com/umairinam76/bookvoice-ai-agentplace/blob/main/docs/tts-streaming-benchmark.csv
 See README for scope.

MIT License
Copyright (c) 2026 Umair Inam
Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.
THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""
import csv
import io
import statistics
import sys
from pathlib import Path

SAMPLE = """scenario,bytes,audioDurationMs,streamingReadyMs,bufferedReadyMs,streamingScheduledEstimateMs,bufferedScheduledEstimateMs,savedMs
Greeting,381024,4320,366,940,486,1060,574
Service selection,522144,5920,163,872,283,992,709
Date collection,359856,4080,179,712,299,832,532
Service overview,1128960,12800,165,1815,285,1935,1650
Booking review,1255968,14240,243,1958,363,2078,1715
Confirmation,635040,7200,180,1038,300,1158,858
"""


def frames(chunks, size=160):
    """Yield complete frames plus one unpadded final remainder if present."""
    pending = bytearray()
    for chunk in chunks:
        pending.extend(chunk)
        used = len(pending) // size * size
        for start in range(0, used, size):
            yield bytes(pending[start:start + size])
        del pending[:used]
    if pending:
        yield bytes(pending)


def run(source):
    rows = list(csv.DictReader(io.StringIO(source)))
    if not rows:
        raise ValueError("No measurements")
    early = [int(r["streamingReadyMs"]) for r in rows]
    late = [int(r["bufferedReadyMs"]) for r in rows]
    if any(x < 0 or x > y or y <= 0 for x, y in zip(early, late)):
        raise ValueError("Invalid paired times")
    gains = [y - x for x, y in zip(early, late)]
    print("Paired responses:", len(rows))
    print("First sample vs full body (mean ms):",
          round(statistics.mean(early), 1), round(statistics.mean(late), 1))
    print("Readiness reduction (%):", round(100 * sum(gains) / sum(late), 1))
    print("Median paired saving (ms):", statistics.median(gains))
    print("Range of paired savings (ms):", min(gains), max(gains))
    # A second, independent test: ten seconds of 8 kHz single-byte samples.
    audio = bytes(range(250)) * 320
    print("chunk_bytes,naive_bytes_lost,carry_bytes_lost")
    for size in (80, 160, 257, 410, 1024):
        chunks = [audio[i:i + size] for i in range(0, len(audio), size)]
        lost = sum(len(c) % 160 for c in chunks)
        output = list(frames(chunks))
        if b"".join(output) != audio or len(output) != 500 or any(len(x) != 160 for x in output):
            raise AssertionError("Frame mismatch")
        print(f"{size},{lost},0")
    if list(frames([b"a" * 157, b"b" * 6])) != [b"a" * 157 + b"bbb", b"bbb"]:
        raise AssertionError("Tail mismatch")


if __name__ == "__main__":
    run(Path(sys.argv[1]).read_text(encoding="utf-8") if len(sys.argv) > 1 else SAMPLE)
