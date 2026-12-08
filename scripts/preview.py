import os
import subprocess

from config import TMP_PATH
from puid import find_problem


def preview(prob_puid: str) -> None:
    preview_path = os.path.join(TMP_PATH, "preview")
    os.makedirs(preview_path, exist_ok=True)

    prob_path = os.path.join(find_problem(prob_puid), f"{prob_puid}.tex")
    os.makedirs(os.path.join(preview_path, prob_puid))


def fetch_tex(prob_path: str) -> list:
    with open("templates/preview.tex") as f:
        tex_template = f.readlines()

    with open(prob_path) as f:
        db_sol = f.readlines()

    prob_statement = []
    prob_solution = []
    prob_comments = []

    cntr = 1
    for line in db_sol:
        if line == "---\n":
            cntr += 1
        elif cntr == 1:
            prob_statement.append(line)
        elif cntr == 2:
            prob_solution.append(line)
        elif cntr == 3:
            prob_comments.append(line)

    # index 2 is based on the fact that we have a newline in input.tex
    prob_statement = prob_statement[2:]
    prob_solution = prob_solution[2:]
    prob_comments = prob_comments[2:]

    return [prob_statement, prob_solution, prob_comments]


fetch_tex(f"{find_problem("2025IMO6")}/2025IMO6.tex")
# preview("ENGL1")
