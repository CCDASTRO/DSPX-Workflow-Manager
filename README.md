# CCDASTRO DSPX Workflow Manager

Post-process an integrated, linear color master in Deep Sky Colors DSPX. The workflow accepts combined OSC, RGB, LRGB, and mapped narrowband images. It offers optional plate solving and color calibration, ordered tool passes, and a choice of a single finished image or separate starless and recombined images.

## Python workflow on DSPX Beta 44

Open an integrated master and choose **Scripts → Run Script File** to select
[ccdastro_workflow.py](scripts/ccdastro_workflow.py). This experimental preview
uses DSPX's Python environment with NumPy. Review DSPX's approval sheet when
the script fingerprint changes. Choose **New image** to preserve the source.

On Beta 44, the script uses **Past white → Rescale** for Arcsinh Stretch on
the main image and the separate stars branch. It uses the original highlight
protection setting on older builds that expose it.

The Python workflow passed 45 synthetic native cases on Windows with Safe
Mode enabled and 11 mock API tests. The native results include expected
refusals, such as an undersized StarNet2 image. GraXpert 3.0.2 does not
provide the deconvolution command. That option requires a newer GraXpert.
The blueprint and Python workflow tests are described separately below.

## Choose a blueprint

| File | Use |
| --- | --- |
| [CCDASTRO Workflow Manager.awf](workflows/CCDASTRO%20Workflow%20Manager.awf) | Main blueprint. Includes StarNet2 routing, adaptive sampled background fitting, optional flux calibration, and the latest tool choices. The new routes have passed DSPX preflight. |
| [Advanced Passes](workflows/CCDASTRO%20Workflow%20Manager%20-%20Advanced%20Passes.awf) | Live-tested fallback for ordered passes and native DSPX star separation. |
| [Linear Color Profiles](workflows/CCDASTRO%20Workflow%20Manager%20-%20Linear%20Color%20Profiles.awf) | Simpler setup with General Color, Broadband Emission, Mapped Narrowband, Galaxy, Star Cluster, and Custom profiles. |

## Install the blueprints on Windows

Installer v1.0.3 includes all three blueprints, the StarNet2 fix, a Safe Mode-compatible releases script for DSPX, and the Windows update checker.

1. In DSPX, open **Edit → Preferences → Workflows** and copy the path shown under **Your blueprints**. **Open Folder** shows the location in File Explorer when the folder already exists.
2. Run the [Windows blueprint installer](https://github.com/CCDASTRO/DSPX-Workflow-Manager/releases/download/blueprints-installer-v1.0.3/CCDASTRO-DSPX-Blueprints-Setup-1.0.3.exe). Paste or browse to that exact **Blueprints** folder, check the path on **Ready to Install**, then select **Install**. Setup installs all three blueprints for the current user.
3. Open or reopen **Process → Workflows…** in DSPX. The three CCDASTRO workflows appear automatically. DSPX keeps its usual fingerprint approval when a blueprint first runs or changes.

If you already registered copies from another folder, DSPX can list those alongside the installer copies. To keep your existing entries and paths, use the manual update instructions below. To remove only the installer-managed copies, open Windows **Settings → Apps → Installed apps** and uninstall **CCDASTRO DSPX Blueprints**.

## Open the releases page from DSPX

1. To find the installed script, choose **Windows Start → CCDASTRO DSPX Blueprints → Open DSPX Scripts Folder**. The default location is `%LOCALAPPDATA%\CCDASTRO\DSPX Blueprints\Scripts`. Manual ZIP users can find [CCDASTRO Check for Updates.py](scripts/CCDASTRO%20Check%20for%20Updates.py) in its `scripts` folder.
2. In DSPX choose **Scripts → Run Without Image…**, select **CCDASTRO Check for Updates.py**, and leave the arguments blank.
3. Review the first-run approval and allow DSPX to open the GitHub releases page. Safe Mode can stay enabled. After the first run, use **Scripts → Recent Scripts → CCDASTRO Check for Updates**.

To keep it in the Scripts panel, use **Scripts → Scripts… → Add Folder…** and select the installed **Scripts** folder when you are ready to approve that folder as a script source.

## Check for updates on Windows

Open **Start → CCDASTRO DSPX Blueprints → Check for Updates** to compare the installed blueprint package with the latest stable installer on GitHub. If an update is available, the checker offers to open its release page. You choose when to download and run the installer.

For optional notices, select **Check for DSPX blueprint updates at Windows sign-in** during setup. The option is off on a fresh install. When enabled, it checks at sign-in, at most once every 24 hours, and only shows a notice when a newer installer is available. To change the setting, rerun setup and select or clear the option. The companion runs separately from DSPX. DSPX app updates and the standalone Python workflow are distributed separately.

## Install the blueprints manually

1. [Download the workflow files](https://github.com/CCDASTRO/DSPX-Workflow-Manager/archive/refs/heads/main.zip) and extract the ZIP to a permanent folder. The three `.awf` files are in its `workflows` subfolder. You can also copy them to a folder you already use for DSPX workflows.
2. In the main DSPX image workspace, open the **Process** menu in the top menu bar. Near the bottom, choose **Workflows…**. In the Workflows window, click **Add File…**, select one `.awf` file, and click **Open**. Repeat for each blueprint you want in the list. DSPX remembers the path to the file, so keep the files in that folder.
3. Check the Workflows list for **CCDASTRO Workflow Manager - Advanced Tools and Handoff** (the main `CCDASTRO Workflow Manager.awf`), **CCDASTRO Workflow Manager - Advanced Passes**, and **CCDASTRO Workflow Manager - Linear Color Profiles**. Selecting an entry shows its file path and approval status.

## Run or guide a blueprint

1. Open an integrated linear color master and make it the active image. Review any stacking borders before gradient correction. A screen stretch is fine on a linear image.
2. Choose **Process → Workflows…**, select the CCDASTRO entry, and click **Run…**. Confirm the target and read the preflight in the Run Blueprint window, then click **Run**. DSPX displays an approval sheet on first use and when the file changes.
3. To work through a blueprint one step at a time, click **Guide…** in the Workflows window. You can also choose **Process → Guided Processing…**, select a blueprint, and click **Guide…**.
4. For a one-off run from a file, choose **Process → Run Blueprint…** and select its `.awf` file. Use **Add File…** if you want a persistent Workflows entry.
5. Pick a profile. **Mapped Narrowband** keeps the mapped palette and bypasses broadband calibration and SCNR. **Star Cluster** keeps the star field together. For an already calibrated broadband master, choose **Preserve Existing Color**.
6. In Main and Advanced Passes, select **Skip** or **1–8 passes** for each repeatable stage. **Finish Passes** ends the stage early. For separate outputs, choose **Starless and Stars Included** and select how much starlight to restore. Review the resulting images before saving.

## Tools and requirements

All three blueprints passed preflight in **DSPX 1.0.0 Beta 44** on Windows. A targeted synthetic RGB run exercised all five Arcsinh steps, the Main blueprint’s StarNet2 output as a separate stars image, and its reduced-star recombination. Moving an earlier Arcsinh step in **History** recomputed the affected steps. Beta 44 History editing is available for images without layers. Earlier real-image blueprint tests used Beta 29.

On Beta 44, the three stars branches use **Past white → Rescale**. The main and Advanced Passes blueprints also set their finishing Arcsinh strength from the image median, so selecting it applies a stretch.

- DSPX plate solving and Gaia calibration need the appropriate DSPX catalogs. SPCC also needs suitable equipment curves and measurable stars.
- The RC Astro choices require the standalone CLI, a valid license, and a configured DSPX integration. StarNet2 and GraXpert also require their respective DSPX external-program setups.
- Adaptive sampled background fitting is a DSPX alternative to AutoDBE. Deep Sharpen correction-only mode and GraXpert AI denoise are alternatives to BlurlessAI and MLDenoise. Optional DSPX SPFC performs flux calibration. PixInsight MGC remains a separate process.
- Earlier real-image tests covered the broadband OSC workflow, fresh plate solving and Gaia SPCC on a combined M42 LRGB master, the palette-preserving mapped narrowband route, and repeated Wavelet Denoise before separation and recombination. Other optional branches still need individual live tests.

## Named export and Lighthouse

Open the result you want to save, then choose **Scripts → Run Script File** and select [CCDASTRO Named Export.py](scripts/CCDASTRO%20Named%20Export.py). The script uses the DSPX Python runtime and DSPX image-saving capability.

Choose the export folder, master name, and output role. Use the same master name for both images if exporting a pair. The script saves one XISF at a time and preserves existing files.

| Role | Name for a master called M42 |
| --- | --- |
| Starless | `M42_Final_Starless.xisf` |
| Stars included | `M42_Final_Recombined.xisf` |
| Single finished image | `M42_Final.xisf` |
| Lighthouse input | `M42_Lighthouse_Input.xisf` |

For Lighthouse, open the exported XISF in PixInsight and select it under **Scripts → Lighthouse Suite → Lighthouse**. Save Lighthouse edits as a separate file. The exporter’s naming and no-overwrite logic were tested with a mock DSPX API. Live XISF export and the Lighthouse round trip still need verification.

## Updates and approvals

Download new versions from this repository. In **Process → Workflows…**, select the existing entry and check the file path shown on the right. Copy the corresponding updated blueprint over that file, keeping its current path and filename. If your main file is named `CCDASTRO Workflow Manager - Advanced Tools and Handoff.awf`, use the updated `CCDASTRO Workflow Manager.awf` as its replacement and keep your local filename. Reopen Workflows to see the updated file status. DSPX asks for approval again when a blueprint’s SHA-256 fingerprint changes. No developer certificate is required. DSPX’s built-in update check covers Deep Sky Colors’ releases. This project distributes updates independently.

CCDASTRO workflow logic and exporter by Chuck Faranda. DSPX process definitions were adapted from the Broadband color and Dual-band color blueprints by Deep Sky Colors.

[DSPX workflow documentation](https://www.deepskycolors.com/astro/docs/tools/DSPX/main/workflows-and-blueprints.html) · [DSPX scripting documentation](https://www.deepskycolors.com/astro/docs/tools/DSPX/main/scripts-and-python.html)

## Build the Windows installer

Compile `installer/UpdateCheck.cs` as a Windows executable with the .NET Framework C# compiler, referencing `System.Windows.Forms.dll` and `System.Web.Extensions.dll`. Run Inno Setup 6 with `installer/DSPXBlueprints.iss` and pass `/DUpdateCheckerExe=<absolute path to the compiled executable>`. Setup packages the checker, the releases script, and the three files in `workflows`. The installed script matches the version tested in DSPX 1.0.0 Beta 44 with Safe Mode enabled.
