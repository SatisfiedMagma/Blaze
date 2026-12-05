import datetime as dt
import os
import subprocess

import tomlkit
from config import *
from puid import puid


def metadata(puid):
    filename = f"{puid}.toml"
    os.makedirs(TMP_PATH, exist_ok=True)
    final_tmp_path = f"{TMP_PATH}/{filename}"
    os.system(f"touch {final_tmp_path}")

    with open(
        "config/metadata_format.toml", "r"
    ) as meta_content:
        metadata_format = meta_content.read()

    with open(f"{TMP_PATH}/{filename}", "w") as meta_copy:
        meta_copy.write(metadata_format)

    current_datetime = dt.datetime.now()
    timestamp = current_datetime.strftime("%d %B, %Y %H:%M")

    with open(final_tmp_path, "r") as f:
        metadata = tomlkit.parse(f.read())

    metadata["created_at"] = timestamp
    metadata["updated_at"] = timestamp

    with open(final_tmp_path, "w") as f:
        f.write(tomlkit.dumps(metadata))

    subprocess.run(f"{EDITOR} {final_tmp_path}", shell=True)

    return metadata


def adder(source: str):

    pass


metadata("24INMO3")
