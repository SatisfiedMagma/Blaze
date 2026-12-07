import os
import subprocess

from config import *
from puid import find_problem


def preview(prob_puid: str) -> None:
    preview_path = os.path.join(TMP_PATH, "preview")
    os.makedirs(preview_path, exist_ok=True)

    prob_path = os.path.join(find_problem(prob_puid), f"{prob_puid}.tex")
    os.makedirs(os.path.join(preview_path, prob_puid))

def make_tex(prob_path: str) -> None:
    with open("templates/preview.tex") as f:
        tex_template = f.readlines()

    with open(prob_path) as f:
        solution = f.read()

    print(solution)


make_tex(find_problem("ENGL1"))
# preview("ENGL1")
