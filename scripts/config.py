import os

EDITOR = os.environ.get("EDITOR")

DATABASE_PATH = os.path.expanduser("~/Documents/Database/")
TMP_PATH = "/tmp/blaze-db"

prob_type_paths = {
    "single": "mcqs/single_correct",
    "multiple": "mcqs/multiple_correct",
    "proof": "proofs",
}
