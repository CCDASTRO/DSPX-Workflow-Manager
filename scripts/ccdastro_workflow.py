# /// script
# requires-python = ">=3.9"
# [tool.dspx]
# name = "CCDASTRO Workflow Manager"
# description = "Configurable integrated-master processing with native DSPX tools, separate star stretches and conservative input checks. New-image output preserves the source."
# author = "CCDASTRO"
# version = "0.1.0"
# api = ">=0.1"
#
# [[tool.dspx.parameters]]
# id = "profile"
# label = "Image profile"
# type = "choice"
# default = "broadband"
# group = "Workflow"
# choices = ["broadband:Broadband RGB or mono", "hoo:OSC dual-band HOO", "mapped:Already mapped narrowband"]
#
# [[tool.dspx.parameters]]
# id = "input_mode"
# label = "Input arrangement"
# type = "choice"
# default = "target"
# group = "Workflow"
# choices = ["target:Image in front", "rgb:Separate registered R/G/B masters"]
#
# [[tool.dspx.parameters]]
# id = "red"
# label = "RED master"
# type = "image"
# default = ""
# group = "RGB inputs"
# optional = true
# relevant-when = "input_mode=rgb"
#
# [[tool.dspx.parameters]]
# id = "green"
# label = "GREEN master"
# type = "image"
# default = ""
# group = "RGB inputs"
# optional = true
# relevant-when = "input_mode=rgb"
#
# [[tool.dspx.parameters]]
# id = "blue"
# label = "BLUE master"
# type = "image"
# default = ""
# group = "RGB inputs"
# optional = true
# relevant-when = "input_mode=rgb"
#
# [[tool.dspx.parameters]]
# id = "input_state"
# label = "Input state"
# type = "choice"
# default = "linear"
# group = "Workflow"
# choices = ["linear:Linear integrated master", "stretched:Already stretched"]
#
# [[tool.dspx.parameters]]
# id = "confirm_linear"
# label = "I confirm the input is linear"
# type = "boolean"
# default = false
# group = "Workflow"
# tip = "Display stretch is fine; a permanent stretch is not. Required for linear input."
#
# [[tool.dspx.parameters]]
# id = "confirm_unmasked"
# label = "No active image mask"
# type = "boolean"
# default = false
# group = "Workflow"
# tip = "Disable the document mask first. DSPX applies masks to the final script result, not per stage."
#
# [[tool.dspx.parameters]]
# id = "report_only"
# label = "Report only - no processing"
# type = "boolean"
# default = false
# group = "Workflow"
#
# [[tool.dspx.parameters]]
# id = "luminance"
# label = "Optional registered luminance"
# type = "image"
# default = ""
# group = "LRGB"
# optional = true
# tip = "Mono L, same dimensions and state as RGB. Uses a luminance-ratio blend, not PI's Lab LRGB algorithm."
#
# [[tool.dspx.parameters]]
# id = "confirm_registered"
# label = "L and RGB registration/state confirmed"
# type = "boolean"
# default = false
# group = "LRGB"
#
# [[tool.dspx.parameters]]
# id = "luminance_amount"
# label = "Luminance blend"
# type = "real"
# default = 0.5
# group = "LRGB"
# min = 0.0
# max = 1.0
#
# [[tool.dspx.parameters]]
# id = "gradient"
# label = "Gradient tool"
# type = "choice"
# default = "BackgroundExtraction"
# group = "Background"
# choices = ["none:Skip", "BackgroundExtraction:DSPX Background Extraction", "GraXpertBackgroundExtraction:GraXpert - separately configured"]
#
# [[tool.dspx.parameters]]
# id = "background_model"
# label = "Background model"
# type = "choice"
# default = "SurfaceSpline"
# group = "Background"
# choices = ["SurfaceSpline:Surface spline", "Polynomial:Polynomial"]
#
# [[tool.dspx.parameters]]
# id = "background_samples"
# label = "Samples per row"
# type = "integer"
# default = 12
# group = "Background"
# min = 2
# max = 100
#
# [[tool.dspx.parameters]]
# id = "background_degree"
# label = "Polynomial degree"
# type = "integer"
# default = 2
# group = "Background"
# min = 1
# max = 8
#
# [[tool.dspx.parameters]]
# id = "background_smoothing"
# label = "Background smoothing"
# type = "real"
# default = 0.25
# group = "Background"
# min = 0.0
# max = 1.0
#
# [[tool.dspx.parameters]]
# id = "calibration"
# label = "Color calibration"
# type = "choice"
# default = "none"
# group = "Color"
# choices = ["none:Skip", "BackgroundNeutralization:Background neutralization", "ColorCalibration:DSPX image-based color calibration", "SpectrophotometricColorCalibration:DSPX SPCC - solved RGB and curves required"]
#
# [[tool.dspx.parameters]]
# id = "red_filter"
# label = "SPCC red filter curve"
# type = "text"
# default = ""
# group = "Color"
# relevant-when = "calibration=SpectrophotometricColorCalibration"
#
# [[tool.dspx.parameters]]
# id = "green_filter"
# label = "SPCC green filter curve"
# type = "text"
# default = ""
# group = "Color"
# relevant-when = "calibration=SpectrophotometricColorCalibration"
#
# [[tool.dspx.parameters]]
# id = "blue_filter"
# label = "SPCC blue filter curve"
# type = "text"
# default = ""
# group = "Color"
# relevant-when = "calibration=SpectrophotometricColorCalibration"
#
# [[tool.dspx.parameters]]
# id = "sensor_qe"
# label = "SPCC sensor QE curve"
# type = "text"
# default = ""
# group = "Color"
# relevant-when = "calibration=SpectrophotometricColorCalibration"
#
# [[tool.dspx.parameters]]
# id = "sharpen"
# label = "Sharpening tool"
# type = "choice"
# default = "none"
# group = "Sharpening"
# choices = ["none:Skip", "AISharpen:Deep Sharpen - DSPX model required", "RLDeconvolution:Richardson-Lucy deconvolution", "MultiscaleSharpen:Multiscale sharpen", "TextureSharpen:Texture sharpen", "FlowSharpen:Flow sharpen", "GraXpertDeconvolution:GraXpert - separately configured"]
#
# [[tool.dspx.parameters]]
# id = "sharpen_amount"
# label = "Sharpening amount"
# type = "real"
# default = 0.3
# group = "Sharpening"
# min = 0.0
# max = 1.0
#
# [[tool.dspx.parameters]]
# id = "star_sharpen_amount"
# label = "Deep Sharpen stars amount"
# type = "real"
# default = 0.2
# group = "Sharpening"
# min = 0.0
# max = 1.0
#
# [[tool.dspx.parameters]]
# id = "rl_iterations"
# label = "RL iterations"
# type = "integer"
# default = 15
# group = "Sharpening"
# min = 1
# max = 200
#
# [[tool.dspx.parameters]]
# id = "auto_psf"
# label = "Measure RL PSF from stars"
# type = "boolean"
# default = true
# group = "Sharpening"
#
# [[tool.dspx.parameters]]
# id = "psf_fwhm"
# label = "Manual RL PSF FWHM (pixels)"
# type = "real"
# default = 3.0
# group = "Sharpening"
# min = 0.8
# max = 20.0
#
# [[tool.dspx.parameters]]
# id = "denoise"
# label = "Noise reduction tool"
# type = "choice"
# default = "NoiseReduction"
# group = "Noise"
# choices = ["none:Skip", "NoiseReduction:DSPX Noise Reduction", "MultiscaleTGVDenoise:DSPX Multiscale TGV", "Wavelets:Wavelets", "GraXpertDenoise:GraXpert - separately configured"]
#
# [[tool.dspx.parameters]]
# id = "noise_placement"
# label = "Noise reduction placement"
# type = "choice"
# default = "after"
# group = "Noise"
# choices = ["before:Before sharpening", "after:After sharpening", "final:Final pass"]
#
# [[tool.dspx.parameters]]
# id = "noise_amount"
# label = "Noise reduction amount"
# type = "real"
# default = 0.35
# group = "Noise"
# min = 0.0
# max = 1.0
#
# [[tool.dspx.parameters]]
# id = "noise_mode"
# label = "DSPX Noise Reduction mode"
# type = "choice"
# default = "Fast"
# group = "Noise"
# choices = ["Fast:Fast", "Quality:Quality - slower on large images"]
#
# [[tool.dspx.parameters]]
# id = "noise_scales"
# label = "TGV scales"
# type = "integer"
# default = 2
# group = "Noise"
# min = 1
# max = 8
#
# [[tool.dspx.parameters]]
# id = "star_removal"
# label = "Star separation tool"
# type = "choice"
# default = "none"
# group = "Stars"
# choices = ["none:Skip", "DeepStarRemoval:DSPX Deep Star Removal - model required", "StarNetStarRemoval:StarNet2 - separately configured", "open:Use an open matching starless image"]
#
# [[tool.dspx.parameters]]
# id = "starless_image"
# label = "Existing starless image"
# type = "image"
# default = ""
# group = "Stars"
# optional = true
# relevant-when = "star_removal=open"
# tip = "Same dimensions/channels and processing state as the input. Read only."
#
# [[tool.dspx.parameters]]
# id = "star_reduction"
# label = "Stars-only size reduction"
# type = "choice"
# default = "none"
# group = "Stars"
# choices = ["none:Skip", "DeepMorphology:DSPX Deep Morphology"]
#
# [[tool.dspx.parameters]]
# id = "star_reduction_amount"
# label = "Stars-only reduction amount"
# type = "real"
# default = 0.2
# group = "Stars"
# min = 0.0
# max = 1.0
#
# [[tool.dspx.parameters]]
# id = "stretch"
# label = "Main/starless stretch"
# type = "choice"
# default = "MaskedStretch"
# group = "Stretch"
# choices = ["none:No stretch", "MaskedStretch:Masked stretch", "ArcsinhStretch:Arcsinh", "HyperbolicStretch:Generalized hyperbolic", "AdaptiveStretch:Adaptive stretch"]
#
# [[tool.dspx.parameters]]
# id = "stretch_amount"
# label = "Arcsinh amount / GHS amount x10"
# type = "real"
# default = 20.0
# group = "Stretch"
# min = 1.0
# max = 100.0
#
# [[tool.dspx.parameters]]
# id = "target_background"
# label = "Masked stretch target background"
# type = "real"
# default = 0.125
# group = "Stretch"
# min = 0.01
# max = 0.5
#
# [[tool.dspx.parameters]]
# id = "stars_stretch"
# label = "Separate stars stretch"
# type = "choice"
# default = "ArcsinhStretch"
# group = "Stars"
# choices = ["none:No stretch", "MaskedStretch:Masked stretch", "ArcsinhStretch:Arcsinh", "HyperbolicStretch:Generalized hyperbolic", "AdaptiveStretch:Adaptive stretch"]
#
# [[tool.dspx.parameters]]
# id = "star_stretch_amount"
# label = "Stars Arcsinh amount / GHS amount x10"
# type = "real"
# default = 10.0
# group = "Stars"
# min = 1.0
# max = 100.0
#
# [[tool.dspx.parameters]]
# id = "blend"
# label = "Star recombination"
# type = "choice"
# default = "screen"
# group = "Stars"
# choices = ["screen:Screen", "add:Additive - highlights may clip", "lighten:Lighten"]
#
# [[tool.dspx.parameters]]
# id = "star_amount"
# label = "Stars strength"
# type = "real"
# default = 1.0
# group = "Stars"
# min = 0.0
# max = 2.0
#
# [[tool.dspx.parameters]]
# id = "keep_branches"
# label = "Also open starless and stars images"
# type = "boolean"
# default = true
# group = "Stars"
#
# [[tool.dspx.parameters]]
# id = "contrast"
# label = "Detail/contrast finishing"
# type = "choice"
# default = "none"
# group = "Finishing"
# choices = ["none:Skip", "Clarity:DSPX Clarity", "HDRCompression:DSPX HDR compression"]
#
# [[tool.dspx.parameters]]
# id = "contrast_amount"
# label = "Clarity amount"
# type = "real"
# default = 0.25
# group = "Finishing"
# min = 0.0
# max = 3.0
#
# [[tool.dspx.parameters]]
# id = "hdr_layers"
# label = "HDR layers"
# type = "integer"
# default = 6
# group = "Finishing"
# min = 1
# max = 16
#
# [[tool.dspx.parameters]]
# id = "scnr_amount"
# label = "Green SCNR - broadband only"
# type = "real"
# default = 0.0
# group = "Finishing"
# min = 0.0
# max = 1.0
#
# [[tool.dspx.parameters]]
# id = "saturation"
# label = "Hue saturation curve offset (0 unchanged)"
# type = "real"
# default = 0.0
# group = "Finishing"
# min = -1.0
# max = 1.0
#
# [[tool.dspx.parameters]]
# id = "range_policy"
# label = "Output range"
# type = "choice"
# default = "rescale"
# group = "Output"
# choices = ["clip:Clip outside 0..1", "rescale:Rescale highlights above 1 then clip negatives"]
#
# [[tool.dspx.parameters]]
# id = "output"
# label = "Result destination"
# type = "choice"
# default = "new"
# group = "Output"
# choices = ["new:New image - keep source unchanged", "replace:Replace target - one Undo restores it"]
# ///

"""CCDASTRO DSPX Workflow: configurable post-processing of integrated masters.

DSPX Python API 0.1; numpy only. Native operations run on temporary working
pixels and are undone immediately. The input is committed only after success,
or left unchanged when producing new images. No downloads or external launches.
The parameter header is generated by tools/build_header.py.
"""
import numpy as np
import dspx

VERSION = "0.1.0"
NONE = "none"


class Refusal(ValueError):
    """An unsupported input or unavailable dependency; leave the input alone."""


def finite(a):
    if not np.isfinite(a).all():
        raise Refusal("Image contains NaN or infinity; repair the input first.")
    return a.astype(np.float32, copy=False)


def summary(a):
    # Bounded sample for advisory statistics, not an SNR or quality grade.
    step = max(1, int(np.ceil(np.sqrt(a.shape[1] * a.shape[2] / 65536))))
    s = a[:, ::step, ::step]
    return {"median": np.median(s, axis=(1, 2)).tolist(),
            "min": float(a.min()), "max": float(a.max()),
            "sample_fraction_at_zero": float(np.mean(s <= 0)),
            "sample_fraction_at_one": float(np.mean(s >= 1))}


def validate_settings(process, settings):
    available = {x["id"]: x for x in dspx.settings(process)["settings"]}
    for key, value in settings.items():
        if key not in available:
            raise Refusal("%s lacks setting %s in this DSPX build." % (process, key))
        spec = available[key]
        if spec["type"] == "choice" and value not in spec["choices"]:
            raise Refusal("Unsupported %s.%s choice %s." % (process, key, value))
        if spec["type"] in ("integer", "real"):
            if not np.isfinite(value):
                raise Refusal("Nonfinite setting %s.%s." % (process, key))
            if "min" in spec and value < spec["min"]:
                raise Refusal("Setting below range: %s.%s." % (process, key))
            if "max" in spec and value > spec["max"]:
                raise Refusal("Setting above range: %s.%s." % (process, key))


def process_pixels(img, pixels, process, **settings):
    """Run a shape-preserving process, then restore the complete target snapshot.

    DSPX run() adds its own checkpoint, in addition to our snapshot before the
    temporary write. Never queue process-generated documents: they are unreadable
    from Python and would outlive this pixel transaction.
    """
    validate_settings(process, settings)
    dspx.log("Using %s: %s" % (process, settings))
    dspx.checkpoint("CCDASTRO temporary stage")
    ran = False
    try:
        img.write(pixels, sample_type="float32")
        # DSPX creates the process checkpoint even if execution later fails.
        ran = True
        result = dspx.run(process, **settings)
        if result.new_images:
            raise Refusal("%s unexpectedly generated documents; unsupported output." % process)
        out = finite(img.pixels())
        if out.shape != pixels.shape:
            raise Refusal("%s unexpectedly changed the image dimensions." % process)
        return out
    finally:
        if ran:
            try:
                dspx.undo()
            except dspx.Error:
                pass
        # A rejected run may not have created its automatic checkpoint.
        # In that case the previous undo already restored our outer snapshot.
        try:
            dspx.undo()
        except dspx.Error:
            pass


def stretch_pixels(img, pixels, method, amount, target):
    if method == NONE:
        return pixels
    if method == "MaskedStretch":
        return process_pixels(img, pixels, method, targetBackground=target,
                              numberOfIterations=100, clippingFraction=0.0,
                              backgroundHigh=1.0)
    if method == "ArcsinhStretch":
        available = {setting["id"] for setting in dspx.settings(method)["settings"]}
        protection = {"pastWhite": "Rescale"} if "pastWhite" in available else {"protectHighlights": True}
        return process_pixels(img, pixels, method, stretch=amount,
                              blackPoint=0.0, **protection)
    if method == "HyperbolicStretch":
        sp = float(np.clip(np.median(pixels[:, ::8, ::8]), 0, 1))
        return process_pixels(img, pixels, method, stretchFactor=min(10.0, amount / 10.0),
                              symmetryPoint=sp, highlightProtection=1.0)
    if method == "AdaptiveStretch":
        return process_pixels(img, pixels, method, useProtection=True, protection=0.01)
    raise Refusal("Unknown stretch choice: %s" % method)


def sharpen_pixels(img, a, p):
    method, amount = p.sharpen, p.sharpen_amount
    if method == NONE:
        return a
    options = {
        "AISharpen": {"amount": amount, "starAmount": p.star_sharpen_amount,
                      "outputMode": "OutputMode_ReplaceTarget"},
        "RLDeconvolution": {"deconvAmount": amount, "deconvIterations": p.rl_iterations,
                            "deconvAutoPSF": p.auto_psf, "deconvManualFwhm": p.psf_fwhm,
                            "outputMode": "OutputMode_ReplaceTarget"},
        "MultiscaleSharpen": {"multiscaleLayer2": 1.0 + amount,
                              "multiscaleLayer3": 1.0 + 0.5 * amount},
        "TextureSharpen": {"textureAmount": amount, "textureSmoothing": 0.25},
        "FlowSharpen": {"flowAmount": amount},
        "GraXpertDeconvolution": {"strength": amount, "target": "Objects"},
    }
    return process_pixels(img, a, method, **options[method])


def denoise_pixels(img, a, p):
    method, amount = p.denoise, p.noise_amount
    if method == NONE:
        return a
    if method == "NoiseReduction":
        settings = {"amount": amount, "detailProtection": 0.6, "starProtection": 0.7,
                    "mode": p.noise_mode}
    elif method == "MultiscaleTGVDenoise":
        settings = {"strength": amount, "amount": 0.8, "scales": p.noise_scales,
                    "mask": True, "maskMode": "MaskMode_Significance"}
    elif method == "Wavelets":
        settings = {"layers": [[True, False, 0.0, True, 3.0, amount, 1, 0.0],
                               [True, False, 0.0, True, 2.0, amount * 0.7, 1, 0.0],
                               [True, False, 0.0, False, 0.0, 0.0, 1, 0.0]],
                    "linearMask": p.input_state == "linear"}
    elif method == "GraXpertDenoise":
        settings = {"strength": amount}
    else:
        raise Refusal("Unknown denoise choice: %s" % method)
    return process_pixels(img, a, method, **settings)


def preflight(img, a, p):
    if min(img.width, img.height) < 3:
        raise Refusal("The image must be at least 3 by 3 pixels.")
    if img.selection is not None:
        raise Refusal("Clear the image selection before running the whole-image workflow.")
    if not p.confirm_unmasked:
        raise Refusal("Disable the image mask and confirm 'No active image mask'.")
    if p.input_state == "linear" and not p.confirm_linear:
        raise Refusal("Confirm that the input is an integrated linear master.")
    if p.input_state == "stretched" and p.stretch != NONE:
        raise Refusal("Stretched input: choose No stretch to prevent a second stretch.")
    if p.input_state == "stretched" and (p.gradient != NONE or p.calibration != NONE):
        raise Refusal("Gradient/color calibration stages require linear input in this port.")
    if p.profile != "broadband" and a.shape[0] != 3:
        raise Refusal("HOO/mapped color profiles need an RGB input.")
    if p.profile == "hoo" and p.input_state != "linear":
        raise Refusal("The HOO mapping requires a linear OSC dual-band master.")
    if p.calibration != NONE and a.shape[0] != 3:
        raise Refusal("Color calibration needs an RGB image; choose Skip for mono.")
    if p.profile != "broadband" and p.calibration != NONE:
        raise Refusal("HOO/mapped profiles: select Skip color calibration; no broadband calibration is assumed.")
    if p.calibration == "SpectrophotometricColorCalibration" and not img.solved:
        raise Refusal("Plate-solve this input in DSPX before choosing SPCC.")
    if p.star_removal != NONE and p.stretch == NONE and p.input_state == "linear" and p.stars_stretch != NONE:
        raise Refusal("Linear starless data cannot be combined with stretched stars; stretch both or neither.")
    if p.star_removal != NONE and p.stretch != NONE and p.stars_stretch == NONE and p.input_state == "linear":
        raise Refusal("Stretch both the starless and star images before recombination.")
    if p.luminance is not None:
        if a.shape[0] != 3 or p.luminance.channels != 1 or p.luminance.shape[1:] != a.shape[1:]:
            raise Refusal("LRGB needs a matching registered mono L and RGB target.")
        if not p.confirm_registered:
            raise Refusal("Confirm L/RGB registration and matching linear/stretched states first.")
        finite(p.luminance.pixels())
    if p.star_removal == "open":
        if p.starless_image is None or p.starless_image.shape != a.shape:
            raise Refusal("Choose a starless image with matching dimensions and channels.")
        if p.gradient != NONE or p.calibration != NONE or p.sharpen != NONE or p.denoise != NONE:
            raise Refusal("An existing starless image must match the input: skip gradient, color, sharpening and noise stages.")
        finite(p.starless_image.pixels())
    if a.min() < 0 or a.max() > 1:
        raise Refusal("Input is outside 0..1; inspect/rescale it before this post-processing workflow.")
    known = {x["id"] for x in dspx.processes()}
    for proc in (p.gradient, p.sharpen, p.denoise, p.stretch, p.stars_stretch,
                 p.star_removal, p.calibration, p.contrast, p.star_reduction):
        if proc not in (NONE, "open") and proc not in known:
            raise Refusal("This DSPX build does not expose %s to scripts." % proc)


def work(img, a, p):
    if p.profile == "hoo":
        # Simple OSC dual-band mapping, not sensor-specific continuum subtraction.
        oiii = 0.5 * (a[1] + a[2])
        a = np.stack((a[0], oiii, oiii)).astype(np.float32)
    if p.gradient == "BackgroundExtraction":
        a = process_pixels(img, a, p.gradient, mode="Automatic", modelType=p.background_model,
                           samplesPerRow=p.background_samples, polyDegree=p.background_degree,
                           smoothing=p.background_smoothing, normalize=True,
                           replaceTarget=True, discardModel=True)
    elif p.gradient == "GraXpertBackgroundExtraction":
        a = process_pixels(img, a, p.gradient, correction="Subtraction",
                           smoothing=p.background_smoothing, createBackground=False)
    if p.calibration == "BackgroundNeutralization":
        a = process_pixels(img, a, p.calibration)
    elif p.calibration == "ColorCalibration":
        a = process_pixels(img, a, p.calibration, catalogWhite="None")
    elif p.calibration == "SpectrophotometricColorCalibration":
        if not all((p.red_filter, p.green_filter, p.blue_filter, p.sensor_qe)):
            raise Refusal("SPCC requires explicit installed RGB filter and sensor-QE curve names.")
        a = process_pixels(img, a, p.calibration, redFilterName=p.red_filter,
                           greenFilterName=p.green_filter, blueFilterName=p.blue_filter,
                           deviceQECurveName=p.sensor_qe, generateStarMaps=False,
                           generateTextFiles=False)
    dspx.progress(0.25, "Sharpening and linear noise reduction")
    if p.noise_placement == "before":
        a = denoise_pixels(img, a, p)
    a = sharpen_pixels(img, a, p)
    if p.noise_placement == "after":
        a = denoise_pixels(img, a, p)
    stars = None
    if p.star_removal != NONE:
        original = a
        if p.star_removal == "open":
            a = p.starless_image.pixels()
            if p.profile == "hoo":
                oiii = 0.5 * (a[1] + a[2])
                a = np.stack((a[0], oiii, oiii)).astype(np.float32)
        else:
            settings = {"linear": p.input_state == "linear"}
            if p.star_removal == "DeepStarRemoval":
                settings.update(outputMode="OutputMode_ReplaceTarget", createStarImage=False)
            else:
                settings.update(starMask=False, starLayer=False)
            a = process_pixels(img, a, p.star_removal, **settings)
        if p.input_state == "linear":
            stars = np.maximum(original - a, 0.0)
        else:
            stars = np.clip((original - a) / np.maximum(1.0 - a, 1e-6), 0.0, 1.0)
    dspx.progress(0.5, "Stretching")
    a = stretch_pixels(img, a, p.stretch, p.stretch_amount, p.target_background)
    if stars is not None and p.input_state == "linear":
        stars = stretch_pixels(img, stars, p.stars_stretch, p.star_stretch_amount, p.target_background)
    if stars is not None and p.star_reduction == "DeepMorphology":
        stars = process_pixels(img, stars, "DeepMorphology", operator="Erosion",
                               structureSize=3, amount=p.star_reduction_amount,
                               reconstruction=True)
    if p.luminance is not None:
        luminance = p.luminance.pixels()
        luminance = stretch_pixels(img, luminance, p.stretch, p.stretch_amount, p.target_background)
        # A luminance ratio blend, not PixInsight's CIELab LRGBCombination.
        rgb_l = np.sum(a * np.array([0.2126, 0.7152, 0.0722], np.float32)[:, None, None], axis=0)
        gain = np.clip(luminance[0] / np.maximum(rgb_l, 1e-6), 0.0, 20.0)
        a = a * ((1.0 - p.luminance_amount) + p.luminance_amount * gain)[None]
        a /= max(1.0, float(a.max()))
    dspx.progress(0.7, "Finishing")
    if p.contrast == "Clarity":
        a = process_pixels(img, a, "Clarity", clarityAmount=p.contrast_amount)
    elif p.contrast == "HDRCompression":
        a = process_pixels(img, a, "HDRCompression", numberOfLayers=p.hdr_layers)
    if p.scnr_amount and a.shape[0] == 3 and p.profile == "broadband":
        a = process_pixels(img, a, "SCNR", amount=p.scnr_amount, colorToRemove="Green")
    if p.saturation and a.shape[0] == 3:
        a = process_pixels(img, a, "Saturation", HS=[[0.0, p.saturation], [1.0, p.saturation]])
    if p.noise_placement == "final":
        a = denoise_pixels(img, a, p)
    starless = a if stars is not None else None
    if stars is not None:
        scaled = np.clip(stars * p.star_amount, 0.0, 1.0)
        if p.blend == "screen":
            a = 1.0 - (1.0 - np.clip(a, 0, 1)) * (1.0 - scaled)
        elif p.blend == "add":
            a = a + scaled
        else:
            a = np.maximum(a, scaled)
    if p.range_policy == "rescale" and a.max() > 1:
        a = a / a.max()
    return finite(np.clip(a, 0, 1)), starless, stars


def make_output(a, name, source):
    a = finite(np.clip(a, 0, 1))
    made = dspx.new(a.shape[2], a.shape[1], a.shape[0])
    made.write(a)
    made.copy_metadata(source)
    made.add_history("CCDASTRO DSPX Workflow " + VERSION)
    return made, name


def main():
    dspx.require_api((0, 1))
    if not dspx.has_image():
        dspx.log("Open an integrated master before running CCDASTRO.", "warning")
        return
    img, p = dspx.image(), dspx.params
    try:
        original = finite(img.pixels())
        if p.input_mode == "rgb":
            inputs = [p.red, p.green, p.blue]
            if not p.confirm_registered or any(x is None for x in inputs):
                raise Refusal("Choose R, G and B masters and confirm their registration/state.")
            if any(x.channels != 1 or x.shape[1:] != original.shape[1:] for x in inputs):
                raise Refusal("R/G/B inputs must be mono and match the target dimensions.")
            original = finite(np.concatenate([x.pixels() for x in inputs], axis=0))
        preflight(img, original, p)
        dspx.log("CCDASTRO DSPX %s; profile %s; input %s; output %s." %
                 (VERSION, p.profile, p.input_state, p.output))
        dspx.log("Input advisory (sampled, not a quality grade): %s" % summary(original))
        if p.report_only:
            dspx.log("Report only: no processing or image changes.")
            return
        if img.header().get("CCDWF") == VERSION and p.input_state == "linear":
            raise Refusal("Already processed by this workflow; review the input state before repeating.")
        result, starless, stars = work(img, original, p)
        outputs = []
        base = img.name or "image"
        if p.output == "new":
            outputs.append(make_output(result, base + "_CCDASTRO", img))
        if p.keep_branches and stars is not None:
            outputs.append(make_output(starless, base + "_CCDASTRO_starless", img))
            outputs.append(make_output(stars, base + "_CCDASTRO_stars", img))
        # Only publish after the full pipeline succeeds. Never save over an input.
        for made, name in outputs:
            made.set_keyword("CCDWF", VERSION, "CCDASTRO DSPX workflow")
            dspx.add_image(made, name)
        if p.output == "replace":
            img.write(result, sample_type="float32")
            img.set_keyword("CCDWF", VERSION, "CCDASTRO DSPX workflow")
            img.add_history("CCDASTRO DSPX Workflow " + VERSION)
        dspx.log("Output advisory: %s" % summary(result))
        dspx.log("CCDASTRO: done. %s. New images need metadata/WCS review before scientific use." %
                 ("Source unchanged; new result opened" if p.output == "new" else "One Undo restores the source"))
    except (Refusal, dspx.Error, PermissionError, OSError) as e:
        dspx.log("CCDASTRO stopped: %s" % e, "warning")
    finally:
        dspx.progress_reset()


if __name__ == "__main__":
    main()
