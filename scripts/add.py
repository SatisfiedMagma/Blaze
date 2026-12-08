import datetime as dt
import os
import subprocess

import tomlkit
from config import *
from puid import puid


def url_cleaner(url):
    cleaned_url = url

    if "https://" in cleaned_url:
        cleaned_url = cleaned_url[8:]

    if "artofproblemsolving" in url:
        cleaned_url = cleaned_url.replace("artofproblemsolving", "aops")

    return cleaned_url


def metadata(prob_source):
    os.makedirs(TMP_PATH, exist_ok=True)
    final_tmp_path = f"{TMP_PATH}/new_entry.toml"
    os.system(f"touch {final_tmp_path}")

    with open("templates/metadata_format.toml", "r") as meta_content:
        metadata_format = meta_content.read()

    with open(final_tmp_path, "w") as meta_copy:
        meta_copy.write(metadata_format)

    with open(final_tmp_path, "r", encoding="utf-8") as f:
        doc = tomlkit.parse(f.read())

    doc["source"] = prob_source

    with open(final_tmp_path, "w", encoding="utf-8") as f:
        f.write(tomlkit.dumps(doc))

    subprocess.run(f"{EDITOR} {final_tmp_path}", shell=True)

    current_datetime = dt.datetime.now()
    timestamp = current_datetime.strftime("%d %B, %Y %H:%M")

    with open(final_tmp_path, "r") as f:
        metadata = tomlkit.parse(f.read())

    metadata["created_at"] = timestamp
    metadata["updated_at"] = timestamp
    metadata["url"] = url_cleaner(metadata["url"])

    with open(final_tmp_path, "w") as f:
        f.write(tomlkit.dumps(metadata))

    os.remove(final_tmp_path)
    return metadata


def adder(source: str):
    prob_data = metadata(source)
    prob_puid = puid(source, prob_data["type"])

    prob_path = (
        f"{DATABASE_PATH}/{prob_type_paths[prob_data["type"]]}/{prob_puid}"
    )
    os.makedirs(prob_path)

    with open(f"{prob_path}/{prob_puid}.toml", "w") as f:
        f.write(tomlkit.dumps(prob_data))

    input_template = "% Problem Statement Here.\n\n---\n% Solution Here.\n\n---\n% Personal Comments Here. (If any)\n"

    tex_path = f"{prob_path}/{prob_puid}.tex"

    with open(tex_path, "w") as f:
        f.write(input_template)

    subprocess.run(f"{EDITOR} {tex_path}", shell=True)

    print("Problem successfully added ✅")


adder("APMO 2005/1")
