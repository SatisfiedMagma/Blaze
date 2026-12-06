import os
import random

# import tomlkit
from config import *

contests_mcq = {
    "JEE Mains": "JM",
    "JEE Advanced": "JA",
    "Mains": "JM",
    "Advanced": "JA",
    "AMC 10A": "10A",
    "AMC 10B": "10B",
    "AMC 12A": "12A",
    "AMC 12B": "12B",
}

# thank you Evan, the following dictionary is taken from
# https://github.com/vEnhance/von/blob/main/von/puid.py
# with open("config/countries.toml", "r") as f:
#     countries = tomlkit.parse(f.read())

contests_proof = {
    "ISI": "UGB",
    "ISI BMath": "BMUGB",
    "ISI BStat": "BSUGB",
    "USAJMO": "JMO",
    "Shortlist": "SL",
    "IMO Shortlist": "SL",
    "Regional Math Olympiad": "RMO",
    "RMO KV": "RMOKV",
    "IOQM KV": "IOQMKV",
    "Baltic Way": "BWAY",
    "Putnam": "PTNM",
}

contests_proof = {k.upper(): v for k, v in contests_proof.items()}

books = {
    "Engel": "ENGL",
    "Excursion": "EXCUR",
    "Problems from the book": "PFTB",
}

books = {k.upper(): v for k, v in books.items()}


def random_puid(prob_type: str):
    return "joe mama"

def puid_adjoiner(
    contest: str, year: str, problem_no: str, counter: int = -1
) -> str:

    if year != "":
        final_puid = year + contest + problem_no
    else:
        final_puid = contest + str(counter)

    return final_puid


def puid(prob_source: str, prob_type: str):
    source = prob_source.strip().upper()

    contest = ""
    year = ""
    problem_no = ""
    counter = -1

    if source == "NULL":
        if prob_type == "proof":
            # do something
            pass
        elif prob_type == "single":
            # do something
            pass
        elif prob_type == "multiple":
            # do something
            pass
    else:
        if "/" in source:
            contest_part, problem_no = source.rsplit("/", 1)
            contest_part = contest_part.strip()
            problem_no = problem_no.strip()

            tokens = contest_part.split()
            year = tokens[-1]
            contest = " ".join(tokens[:-1])
        else:
            contest = source
            counter = 1

            if contest in books:
                contest = books[contest]
            else:
                raise ValueError("No such source found.")

            directories = [
                entry.name
                for entry in os.scandir(
                    f"{DATABASE_PATH}/{prob_type_paths[prob_type]}"
                )
            ]

            filtered_directories = [
                s for s in directories if s.startswith(contest)
            ]

            if len(filtered_directories) > 0:
                cntr_list = []
                for entry in filtered_directories:
                    cntr_list.append(
                        int(entry[len(entry.rstrip("0123456789")) :])
                    )  # basically, extract the digits at the end the puid string
                counter = max(cntr_list) + 1

        if prob_type == "proof":
            if contest in contests_proof:
                contest = contests_proof[contest]
        else:
            if contest in contests_mcq:
                contest = contests_mcq[contest]

        final_puid = puid_adjoiner(contest, year, problem_no, counter)

        return final_puid


print(puid("Engel", "proof"))
