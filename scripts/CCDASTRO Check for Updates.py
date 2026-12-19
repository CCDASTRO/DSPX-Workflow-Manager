# /// script
# requires-python = ">=3.9"
#
# [tool.dspx]
# name = "CCDASTRO Check for Updates"
# description = "Open the CCDASTRO DSPX Workflow Manager releases page in your browser."
# author = "CCDASTRO"
# category = "Utilities"
# version = "1.0"
# runs-on = "none"
# ///
"""Open the workflow releases page through DSPX's browser handoff."""

import webbrowser

import dspx


RELEASES_URL = "https://github.com/CCDASTRO/DSPX-Workflow-Manager/releases"


if __name__ == "__main__":
    if not webbrowser.open(RELEASES_URL):
        dspx.log("Release page did not open. Visit " + RELEASES_URL, "warning")
