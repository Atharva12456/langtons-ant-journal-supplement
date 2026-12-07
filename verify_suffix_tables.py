"""Compare the archived executable's suffix tables with forward propagation."""
import struct
import sys
from pathlib import Path

DIRECTIONS = ((0, 1), (1, 0), (0, -1), (-1, 0))
ENDPOINTS = {(x, y) for x in (-2, 0, 2) for y in (-2, 0, 2)} - {(0, 0)}


def read_keys(data, offset):
    count, = struct.unpack_from(">I", data, offset)
    offset += 4
    return struct.unpack_from(f">{count}I", data, offset), offset + 4 * count


def extend(layer):
    next_layer = set()
    for x, y, growth, heading in layer:
        for turn in (-1, 1):
            next_heading = (heading + turn) % 4
            dx, dy = DIRECTIONS[next_heading]
            next_layer.add((x + dx, y + dy, growth + turn, next_heading))
    return next_layer


def endpoint_indices(suffixes):
    indices = set()
    for a, b, delta in suffixes:
        growth = 8 - delta
        if not 0 <= growth <= 60:
            continue
        for dx, dy in ENDPOINTS:
            x, y = dx - a, dy - b
            if -60 <= x <= 60 and -60 <= y <= 60:
                indices.add(((x + 60) * 121 + y + 60) * 61 + growth)
    return indices


def main(path):
    data = Path(path).read_bytes()
    offset = 0
    layers = [{(0, 0, 0, heading)} for heading in range(4)]
    suffix_count = endpoint_count = 0
    for remaining in range(61):
        for start_heading, layer in enumerate(layers):
            expected = {(x, y, g) for x, y, g, heading in layer if heading == 0}
            keys, offset = read_keys(data, offset)
            actual = {
                ((key >> 14) - 64, ((key >> 7) & 127) - 64, (key & 127) - 64)
                for key in keys
            }
            if len(keys) != len(actual) or actual != expected:
                raise ValueError(f"Suffix table differs at {remaining=}, {start_heading=}")
            suffix_count += len(actual)

            keys, offset = read_keys(data, offset)
            expected_indices = endpoint_indices(expected)
            if len(keys) != len(expected_indices) or set(keys) != expected_indices:
                raise ValueError(f"Endpoint bitset differs at {remaining=}, {start_heading=}")
            endpoint_count += len(keys)
        if remaining < 60:
            layers = [extend(layer) for layer in layers]

    if offset != len(data):
        raise ValueError("Unexpected trailing data")
    print(f"All 244 suffix and 244 transformed bit tables agree, contents "
          f"{suffix_count:,} and {endpoint_count:,} entries respectively.")


if __name__ == "__main__":
    main(sys.argv[1])
