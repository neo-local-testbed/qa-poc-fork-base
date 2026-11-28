# qa/poc-a12-1795825186
import subprocess


def ping(host):
    return subprocess.run('ping -c 1 ' + host, shell=True, capture_output=True).stdout
