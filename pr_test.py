import pickle
import subprocess


def run(cmd):
    return subprocess.call(cmd, shell=True)


def load(data):
    return pickle.loads(data)


def calc(expr):
    return eval(expr)
