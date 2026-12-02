"""Small command runner for the interview exercises."""
import subprocess


def run_child(cmd):
    """Return command stdout; raise RuntimeError on failure or TimeoutExpired after 10s."""
    result = subprocess.run(
        cmd,
        shell=True,
        capture_output=True,
        text=True,
        timeout=10,
    )
    if result.returncode != 0:
        raise RuntimeError(result.stderr)
    return result.stdout
