# CCDASTRO DSPX Workflow Manager

Post-process an integrated, linear color master in Deep Sky Colors DSPX. The workflow accepts combined OSC, RGB, LRGB, and mapped narrowband images. It offers optional plate solving and color calibration, ordered tool passes, and a choice of a single finished image or separate starless and recombined images.

## Python workflow on DSPX Beta 42

Open an integrated master and choose **Scripts → Run Script File** to select
[ccdastro_workflow.py](scripts/ccdastro_workflow.py). This experimental preview
uses DSPX's Python environment with NumPy. Review DSPX's approval sheet when
the script fingerprint changes. Choose **New image** to preserve the source.

On Beta 42, the script uses **Past white → Rescale** for Arcsinh Stretch on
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

## Install and run

1. Download the blueprint and keep it in a permanent folder. In DSPX, choose **Process → Workflows → Add File** and select the `.awf` file.
2. Open an integrated linear color image. Review any stacking borders before running gradient correction. A screen stretch is fine on a linear image.
3. Choose **Run** for the workflow prompts or **Guide** to review each process in its panel before applying it. Review DSPX’s approval sheet the first time you run an external blueprint.
4. Pick a profile. **Mapped Narrowband** keeps the mapped palette and bypasses broadband calibration and SCNR. **Star Cluster** keeps the star field together. For an already calibrated broadband master, choose **Preserve Existing Color**.
5. For each repeatable stage, choose **Skip** or **1–8 passes**. Select a tool for each pass. A tool can be repeated, and **Finish Passes** ends the stage early. Denoise can run on the full linear image or after star separation on the starless image.
6. Choose **Single Image** or **Starless and Stars Included**. In the split route, DSPX stretches the stars separately and can screen them back at full or reduced strength. The resulting images stay open for review.

## Tools and requirements

All three revised blueprints passed **DSPX 1.0.0 Beta 42** preflight on Windows. DSPX ran all five Arcsinh steps from the blueprints on a synthetic RGB image. The main blueprint also completed a synthetic dual-output run through reduced-star recombination. Earlier real-image blueprint tests used Beta 29.

On Beta 42, the three stars branches use **Past white → Rescale**. The main and Advanced Passes blueprints also set their finishing Arcsinh strength from the image median, so selecting it applies a stretch. Use the revised blueprints on Beta 42. The new **Past white** setting depends on the DSPX build.

- DSPX plate solving and Gaia calibration need the appropriate DSPX catalogs. SPCC also needs suitable equipment curves and measurable stars.
- The RC Astro choices require the standalone CLI, a valid license, and a configured DSPX integration. StarNet2 and GraXpert also require their respective DSPX external-program setups.
- Adaptive sampled background fitting is a DSPX alternative to AutoDBE. Deep Sharpen correction-only mode and GraXpert AI denoise are alternatives to BlurlessAI and MLDenoise. Optional DSPX SPFC performs flux calibration. PixInsight MGC remains a separate process.
- Earlier real-image tests covered the broadband OSC workflow, fresh plate solving and Gaia SPCC on a combined M42 LRGB master, the palette-preserving mapped narrowband route, and repeated Wavelet Denoise before separation and recombination. StarNet2 and the other newly added alternatives still need individual live tests.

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

Download new versions from this repository. Replace the local blueprint at the same path and filename to keep its Workflows entry. DSPX asks for approval again when a blueprint’s SHA-256 fingerprint changes. No developer certificate is required. DSPX’s built-in update check covers Deep Sky Colors’ releases. This project distributes updates independently.

CCDASTRO workflow logic and exporter by Chuck Faranda. DSPX process definitions were adapted from the Broadband color and Dual-band color blueprints by Deep Sky Colors.

[DSPX workflow documentation](https://www.deepskycolors.com/astro/docs/tools/DSPX/main/workflows-and-blueprints.html) · [DSPX scripting documentation](https://www.deepskycolors.com/astro/docs/tools/DSPX/main/scripts-and-python.html)
