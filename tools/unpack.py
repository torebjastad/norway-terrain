"""Unpack a release and check it: python3 tools/unpack.py terrain.tar site/v1

Stops if a square that index.json lists is missing or is another one, or if there is a file it does not list.
"""
import hashlib, json, os, re, sys, tarfile

archive, out = sys.argv[1:]
wanted, got = {}, 0
with tarfile.open(archive) as tar:
    for info in tar:
        data = tar.extractfile(info).read() if info.isfile() else sys.exit(f'{info.name}: not a file')
        if info.name == 'index.json':            # (the first one)
            for level in json.loads(data)['levels']:
                f = 0
                for r, row in enumerate(level['rows']):
                    for c, kind in enumerate(row):
                        if kind == '1':
                            wanted[f"{level['name']}/{level['i0'] + c}_{level['j1'] - r}.bin"] = level['hashes'][6 * f:6 * f + 6]
                            f += 1
        elif not re.fullmatch(r'(band|mid|far)/-?\d+_-?\d+\.bin', info.name) or wanted.pop(info.name, None) != hashlib.sha256(data).hexdigest()[:6]:
            sys.exit(f'{info.name} is not in the list')
        path = os.path.join(out, info.name)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'wb') as f:
            f.write(data)
        got += 1
if wanted or not got:
    sys.exit(f'{len(wanted)} squares are missing, such as {next(iter(wanted), "all")}')
print(f'{out}: {got} files')
