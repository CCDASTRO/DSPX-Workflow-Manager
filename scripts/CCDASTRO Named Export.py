# /// script
# requires-python = ">=3.9"
#
# [tool.dspx]
# name = "CCDASTRO Named Export"
# description = "Export the active finished image as a named XISF, optionally for PixInsight Lighthouse."
# author = "CCDASTRO"
# category = "Utilities"
# version = "1.0"
# api = ">=0.3"
# runs-on = "image"
#
# [[tool.dspx.parameters]]
# id = "folder"
# label = "Export folder"
# type = "folder"
#
# [[tool.dspx.parameters]]
# id = "stem"
# label = "Master name"
# type = "text"
# tip = "Use the same base name when exporting both finished images."
#
# [[tool.dspx.parameters]]
# id = "role"
# label = "Output role"
# type = "choice"
# choices = ["starless:Starless", "combined:Stars included", "single:Single finished image", "lighthouse:Lighthouse input"]
# default = "combined"
# ///
"""Save the active workflow output with an explicit role and no overwrite."""
from pathlib import Path
import re

import dspx


SUFFIXES = {
    "starless": "_Final_Starless",
    "combined": "_Final_Recombined",
    "single": "_Final",
    "lighthouse": "_Lighthouse_Input",
}


def output_path(folder, stem, role):
    folder = str(folder).strip()
    stem = str(stem).strip()
    if not folder or not Path(folder).is_absolute():
        raise ValueError("Choose an absolute export folder.")
    if not stem or re.search(r'[<>:"/\\|?*\x00-\x1f]', stem) or stem.endswith("."):
        raise ValueError("Enter a master name without path separators or Windows filename punctuation.")
    if role not in SUFFIXES:
        raise ValueError("Choose an output role.")
    return Path(folder) / (stem + SUFFIXES[role] + ".xisf")


def main():
    params = dspx.params
    try:
        destination = output_path(params.folder, params.stem, params.role)
        saved = dspx.image().save(str(destination), overwrite=False)
    except FileExistsError:
        dspx.message("An export with that name already exists. Choose a different master name.", kind="warning")
        return
    except (ValueError, OSError) as error:
        dspx.message(str(error), kind="error")
        return
    dspx.log("CCDASTRO export: " + str(saved))
    if params.role == "lighthouse":
        dspx.message(
            "Saved " + str(saved) + "\nOpen this XISF in PixInsight and select it in Scripts > Lighthouse Suite > Lighthouse."
        )


if __name__ == "__main__":
    main()
