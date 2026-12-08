# Local gate test: run main.py the way the competition harness does and
# hold the artifact to the gate the sealed scorer applies - /output/
# entry.txt (here a temp dir via MAKEFUN_OUTPUT_DIR) must be UTF-8 text
# of 1 to 600 characters, not only white space.

import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        run = subprocess.run(
            [sys.executable, os.path.join(HERE, "main.py")],
            env=env, capture_output=True, text=True,
        )
        assert run.returncode == 0, f"main.py exited {run.returncode}: {run.stderr}"
        path = os.path.join(tmp, "entry.txt")
        raw = open(path, "rb").read()
        text = raw.decode("utf-8")  # raises unless valid UTF-8
        chars = len(text)
        assert 1 <= chars <= 600, f"entry.txt is {chars} characters, gate is 1..600"
        assert text.strip(), "entry.txt is only white space"
        # Determinism: a second run must write identical bytes.
        run2 = subprocess.run(
            [sys.executable, os.path.join(HERE, "main.py")],
            env=env, capture_output=True, text=True,
        )
        assert run2.returncode == 0
        assert open(path, "rb").read() == raw, "second run wrote different bytes"
        print(f"ok: entry.txt is {chars} characters, UTF-8, deterministic")
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
