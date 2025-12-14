import subprocess
import logging

def run(script, args, wait=False):
    """
    Run a wrapper script with arguments.
    - script: full path to .sh
    - args: list of arguments
    - wait: block until completion
    """
    cmd = [script] + args

    logging.getLogger("rcbs").info("Executing: %s", " ".join(cmd))

    if wait:
        return subprocess.call(cmd)
    else:
        subprocess.Popen(cmd)
        return 0
