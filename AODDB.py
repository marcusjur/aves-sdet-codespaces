"""Minimal server extract for the SDET interview; no production imports."""
import random
import re
import string
import subprocess
import sys
from datetime import date, datetime


def TGPOST(chat_id, message):
    """Local stand-in: no network; candidates can monkeypatch this function."""
    eprint(f"[TGPOST stub] {message}")


def eprint(*args, **kwargs):
    print(*args, file=sys.stderr, **kwargs)


def run_child(cmd, exit=True, verbose=True, check_exit_status=False, agree_when_prompted=False):
    seed = ''.join(random.choice(string.ascii_uppercase + string.digits) for _ in range(7))

    if verbose:
        eprint(f"RUNNING ({seed}/{str(date.today().strftime('%Y-%m-%d'))}/{str(datetime.now().strftime('%H:%M:%S'))}): {cmd}")

    stdin_source = None
    mv_match = re.search(r'(?:^|[;&|]\s*)(?:\S+/)?mv\s', cmd)
    if mv_match:
        if agree_when_prompted:
            pos = mv_match.end() - 1
            cmd = cmd[:pos] + ' -f' + cmd[pos:]
        else:
            stdin_source = subprocess.DEVNULL

    child = subprocess.Popen(cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, stdin=stdin_source)
    stdout, stderr = child.communicate()
    line = None
    for line in stderr.decode().strip().split('\n'):
        if (verbose):
            eprint(seed + " STDERR:" + line, end = '\n')
    stderr = stderr.decode()
    if check_exit_status:
        try:
            if line is None or not (line=='' or 'exit status 0' in line.lower()):
                TGPOST(None, f'Command exited with non-zero status: {cmd}')
                TGPOST(None, stderr)
        except:
            TGPOST(None, f'Command exited with non-zero status: {cmd}')
    child.stderr.close()
    child.wait()

    stdout = stdout.decode("utf-8")
    if (not(child.returncode == 0)):
        if (exit):
            raise Exception(f"ERROR WITH '{cmd}' / ({seed})\nSTDERR: {stderr} \n CODE: {str(child.returncode)}")
        elif verbose:
            eprint(f"ERROR WITH '{cmd}' / ({seed}): ERROR CODE: {str(child.returncode)}")
        #raise Exception(f"ERROR WITH '{cmd}': " + str(child.returncode))
    if ((verbose)and(len(stdout) > 1)):
        for line in stdout.split('\n'):
            eprint('(' + seed + ") STDOUT:" + line)
    child.stdout.close()
    return (stdout)
