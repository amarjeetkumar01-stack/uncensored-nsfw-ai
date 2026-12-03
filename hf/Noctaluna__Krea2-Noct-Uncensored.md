---
license: "other"
license_name: "krea-2-community-license"
license_link: "https://huggingface.co/Noctaluna/Krea2-Noct-Uncensored/blob/main/LICENSE.pdf"
base_model: "krea/Krea-2-Turbo"
base_model_relation: "merge"
library_name: "diffusion-single-file"
pipeline_tag: "text-to-image"
tags:
  - "text-to-image"
  - "krea-2"
  - "comfyui"
  - "int8"
  - "photorealistic"
  - "uncensored"
  - "nsfw"
  - "not-for-all-audiences"
widget:
  - output:
      url: "images/01.jpg"
  - output:
      url: "images/02.jpg"
---

# Krea Noct: Krea 2 Uncensored Realism

A photoreal Krea 2 merge for NSFW work, built on the official Krea 2 Turbo. Explicit prompts work with no bypass LoRA, in 8 steps.

**The full gallery with prompts, the int4, fp8 and bf16 files and the reviews are on Civitai: [Krea Noct](https://civitai.com/models/2952260).**

## What it does well

- Explicit scenes (missionary, oral, from behind) and full-body nudes with natural bodies, no LoRA
- Phone-snapshot and flash looks, daylight interiors, outdoor scenes
- Anime, illustration and 3D too, with no LoRA
- Plain-caption prompts: who, what she does, where, the light

## File

| file | size | use |
|---|---|---|
| `KreaNoct_V4_int8_convrot.safetensors` | 12.6 GB | v4.0, 12 GB cards and up, ComfyUI 0.37 or newer, core nodes only |
| `KreaNoct_V3_int8_convrot.safetensors` | 12.6 GB | v3.0, the previous version |

It goes in `models/diffusion_models` and loads with the Load Diffusion Model node. On 8 GB cards, take the int4 mixed file from the Civitai page (about 1.4x faster).

## Settings

8 steps, cfg 1, euler, simple, 1024x1536, no upscale needed and no negative prompt.

- Text encoder: [`qwen3vl_4b_fp8_scaled.safetensors`](https://huggingface.co/Comfy-Org/Krea-2/blob/main/text_encoders/qwen3vl_4b_fp8_scaled.safetensors) in `models/text_encoders`
- VAE: [`qwen_image_vae.safetensors`](https://huggingface.co/Comfy-Org/Krea-2/blob/main/vae/qwen_image_vae.safetensors) in `models/vae`

8 steps is the sweet spot; go to 12 or 16 if hands or small text bother you. Describe the face in one clause and it stays consistent across seeds. Full-body framing and an off-camera gaze give the most natural results.

## How to prompt

Write the prompt like a caption for a photo that already exists, in full sentences: the kind of shot first, then the person, the pose, the setting and the light. Name what should be visible (a stack of books on the floor, morning light from the left) rather than moods or quality words. Tag lists and words like "masterpiece" or "8k" work worse.

Template: `An amateur photograph of <who, hair, build>, <pose and where>, <where she looks>. <Light source and direction>, <two or three props>. Full body from <angle>, phone camera look, natural skin.`

Example (seed 41091, the settings above): *An amateur phone photograph of a nude woman in her twenties with long brown hair and full breasts, sitting on the worn wooden steps of an old farmhouse staircase, her knees together and turned to one side, one hand on the banister, looking up toward the landing. Morning sun from a small window on the stair wall lays a bright square of light across her thighs and belly, a basket of folded linen on the step below her and a coat hanging on a peg. Full body from the bottom of the stairs, natural skin texture.*

## License

Krea Noct is a derivative of Krea 2 and follows the Krea 2 Community License (`LICENSE.pdf`). The model itself may not be sold. Don't use it on real people; every character must be an adult.

中文：Krea 2 写实无审查融合模型，无需绕过 LoRA，也能画动漫与插画。8 步、cfg 1、euler/simple、1024×1536。int8 convrot 需 12G 显存；8G 显存请在 Civitai 页面下载 int4 版本。
