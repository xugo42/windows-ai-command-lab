"""Show how a later successful line can hide a child's exit code in PowerShell 7."""
import os
import shutil
import subprocess
import sys

shell = shutil.which("pwsh")
if not shell:
    raise SystemExit("PowerShell 7 (pwsh) is required for this example.")
env = dict(os.environ, LAB_PYTHON=sys.executable)
child = """& $env:LAB_PYTHON -I -B -c 'import sys; sys.exit(23)'"""
for expected, action in [
    (0, "Write-Output 'finished'"),
    (23, "$rc = $LASTEXITCODE; Write-Output 'finished'; exit $rc"),
]:
    proc = subprocess.run(
        [shell, "-NoProfile", "-NonInteractive", "-Command", child + "; " + action],
        env=env, capture_output=True, timeout=15,
    )
    if proc.returncode != expected or proc.stdout.strip() != b"finished" or proc.stderr:
        raise SystemExit(f"Unexpected result ({proc.returncode}). Check your shell version and Python path.")
    print(f"child=23 | outer={proc.returncode}")
