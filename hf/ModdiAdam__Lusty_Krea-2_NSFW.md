---
license: other
license_name: krea-2-license
license_link: https://huggingface.co/Comfy-Org/Krea-2/blob/main/LICENSE.md
language:
- en
metrics:
- FID
- CLIP-Score
base_model: Comfy-Org/Krea-2
new_version: Lusty_Krea-2_NSFW
pipeline_tag: text-to-image
library_name: diffusers
tags:
- text-to-image
- nsfw
- gguf
- krea-2
- comfyui
- mature
extra_gated_fields:
  Name: text
  Email: text
  Country: text
  Organization or Affiliation: text
  I agree to not use this model to generate illegal or non-consensual intimate content: checkbox
---

# Lusty Krea-2 NSFW

**Lusty Krea-2 NSFW** is a Krea-2 based text-to-image model focused on high-quality image generation with enhanced support for mature and NSFW-oriented prompts.

The model is released in **GGUF** format for local generation and is primarily intended for use with **ComfyUI** and compatible GGUF loaders.

> **18+ / Mature Content:** This model is intended for mature audiences.

## Model Files

| Quantization | Size | Download |
|---|---:|---|
| **Q8_0** | 14.6 GB | [Download](https://huggingface.co/ModdiAdam/Lusty_Krea-2_NSFW/resolve/main/Lusty_Krea-2_NSFW-Q8_0.gguf?download=true) |
| **Q4_K_M** | 8.32 GB | [Download](https://huggingface.co/ModdiAdam/Lusty_Krea-2_NSFW/resolve/main/Lusty_Krea-2_NSFW-Q4_K_M.gguf?download=true) |

**Q8_0** is recommended when sufficient VRAM/RAM is available.

**Q4_K_M** is intended for systems where lower memory usage is preferred.

---

## Recommended Components

Use the following components from the official [Comfy-Org/Krea-2](https://huggingface.co/Comfy-Org/Krea-2) repository.

### VAE

`qwen_image_vae.safetensors`

[Download VAE](https://huggingface.co/Comfy-Org/Krea-2/resolve/main/vae/qwen_image_vae.safetensors)

### Text Encoder

`qwen3vl_4b_fp8_scaled.safetensors`

[Download Text Encoder](https://huggingface.co/Comfy-Org/Krea-2/resolve/main/text_encoders/qwen3vl_4b_fp8_scaled.safetensors)

---

## ComfyUI Setup

Install a **GGUF-compatible loader** for ComfyUI, then place the model and supporting components in the appropriate directories.

A typical setup is:

```text
ComfyUI/
└── models/
    ├── diffusion_models/
    │   └── Lusty_Krea-2_NSFW-*.gguf
    │
    ├── text_encoders/
    │   └── qwen3vl_4b_fp8_scaled.safetensors
    │
    └── vae/
        └── qwen_image_vae.safetensors
```

Depending on your ComfyUI version, GGUF loader, or workflow, the text encoder may use a different model directory.

---

## Basic Workflow

The general generation flow is:

```text
Text Prompt
     ↓
Text Encoder
     ↓
Lusty Krea-2 NSFW
     ↓
Sampler
     ↓
VAE Decode
     ↓
Image
```

Use a workflow compatible with the Krea-2 architecture and your chosen GGUF loader.

---

## Prompting

The model works with both concise and detailed natural-language prompts.

For more controlled generations, describe the elements that matter most:

```text
subject + appearance + clothing/style + pose/action +
environment + lighting + composition + visual style
```

For example:

```text
An adult woman with long wavy hair, wearing an elegant black
dress, standing in a modern apartment, soft cinematic lighting,
natural skin texture, shallow depth of field, photorealistic
photography, highly detailed
```

Detailed prompts can provide more control over composition and appearance, while shorter prompts can produce more spontaneous results.

---

## Verification

A model verification report is included in the repository:

[**verification_report.md**](https://huggingface.co/ModdiAdam/Lusty_Krea-2_NSFW/blob/main/verification_report.md)

---

## Credits

**Base model:** Krea-2 by [Krea](https://huggingface.co/krea)

**ComfyUI components:** [Comfy-Org/Krea-2](https://huggingface.co/Comfy-Org/Krea-2)

**Model:** Lusty Krea-2 NSFW by [ModdiAdam](https://huggingface.co/ModdiAdam)

---

## License

This model is based on **Krea-2** and is subject to the applicable Krea-2 license terms.

[**View the Krea-2 License**](https://huggingface.co/Comfy-Org/Krea-2/blob/main/LICENSE.md)

Please review the license before downloading or using the model.

---

## Safety

This model is intended for mature audiences.

Do not use it to generate:

- Sexual content involving minors
- Non-consensual intimate imagery
- Illegal content
- Content that violates applicable laws
- Content that violates the model license or platform rules

Users are responsible for ensuring that their use of the model complies with applicable laws, licenses, and platform policies.