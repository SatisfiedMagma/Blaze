import os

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

contests_mcq = {k.upper(): v for k, v in contests_mcq.items()}

# thank you Evan, the following dictionary is taken from
# https://github.com/vEnhance/von/blob/main/von/puid.py
# with open("config/countries.toml", "r") as f:
#     countries = tomlkit.parse(f.read())

contests_proof = {
    "ISI": "UGB",
    "ISI BMath": "BMUGB",
    "ISI BStat": "BSUGB",
    "USAJMO": "JMO",
    "ISL": "SL",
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
    "pftb": "PFTB",
}

books = {k.upper(): v for k, v in books.items()}


def unknown_puid(prob_type: str):
    prefixes = {"proof": "PROOF", "single": "SINGLE", "multiple": "MULT"}

    counter = 1
    directories = [
        entry.name
        for entry in os.scandir(f"{DATABASE_PATH}/{prob_type_paths[prob_type]}")
    ]

    filtered_directories = [
        s for s in directories if s.startswith(prefixes[prob_type])
    ]

    if len(filtered_directories) > 0:
        cntr_list = []
        for entry in filtered_directories:
            cntr_list.append(
                int(entry[len(entry.rstrip("0123456789")) :])
            )  # basically, extract the digits at the end the puid string
        counter = max(cntr_list) + 1

    unknown_puid = prefixes[prob_type] + str(counter)

    return unknown_puid


def puid_adjoiner(
    contest: str, year: str, problem_no: str, counter: int = -1
) -> str:

    if year != "":
        if problem_no == "":
            final_puid = year + contest + str(counter)
        else:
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

    final_puid = ""

    if source == "NULL":
        final_puid = unknown_puid(prob_type)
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
            tokens = source.split()

            if tokens[-1].isdigit() and len(tokens[-1]) == 4:
                year = tokens[-1]
                contest = " ".join(tokens[:-1])

            counter = 1

            if contest in books:
                contest = books[contest]

            directories = [
                entry.name
                for entry in os.scandir(
                    f"{DATABASE_PATH}/{prob_type_paths[prob_type]}"
                )
            ]
            mapped_contest = contest

            if prob_type == "proof":
                if contest in contests_proof:
                    mapped_contest = contests_proof[contest]
            else:
                if contest in contests_mcq:
                    mapped_contest = contests_mcq[contest]

            if year != "":
                filtered_directories = [
                    s for s in directories if s.startswith(year + mapped_contest)
                ]
            else:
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

print(puid("CMI 2013/B4", "single"))

# this one is by AI
def find_problem(puid: str) -> str:
    locations = [
        os.path.join(DATABASE_PATH, "proofs", puid),
        os.path.join(DATABASE_PATH, "mcqs", "single_correct", puid),
        os.path.join(DATABASE_PATH, "mcqs", "multiple_correct", puid),
    ]

    matches = [path for path in locations if os.path.isdir(path)]

    if not matches:
        raise FileNotFoundError(f"Problem {puid} not found")

    if len(matches) > 1:
        raise ValueError(f"Duplicate PUID: {puid}")

    return matches[0]
