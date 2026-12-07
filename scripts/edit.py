import subprocess

from config import *
from puid import find_problem


def edit(prob_puid: str, meta: bool = False):
    prob_path = os.path.join(find_problem(prob_puid), f"{prob_puid}.tex")

    if meta == True:
        prob_path = os.path.join(find_problem(prob_puid), f"{prob_puid}.toml")

    subprocess.run(f"{EDITOR} {prob_path}", shell=True)


edit("ENGL1")
