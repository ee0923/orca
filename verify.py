"""Reject an empty customization or changes to reviewed inputs before packaging."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess

root = Path('source').resolve()
lock = json.loads(Path('sources.lock.json').read_text())
head = subprocess.check_output(['git', '-C', root, 'rev-parse', 'HEAD'], text=True).strip()
if head != lock['commit']:
    raise SystemExit('Orca source revision mismatch')
target = 'androidFiles' if (root / '.git/orca-android').is_file() else 'verifiedFiles'
for name, digest in lock[target].items():
    path = root / name
    # A deleted source must stay absent, including dangling symlinks.
    if path.is_symlink() or path.resolve() != path:
        raise SystemExit(f'Orca customization mismatch: {name}')
    if digest is None:
        if path.exists():
            raise SystemExit(f'Orca customization mismatch: {name}')
    elif not path.is_file() or sha256(path.read_bytes()).hexdigest() != digest:
        raise SystemExit(f'Orca customization mismatch: {name}')
