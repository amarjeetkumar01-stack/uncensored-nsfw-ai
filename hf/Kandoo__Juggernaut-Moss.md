---
license: apache-2.0
base_model: OpenMOSS-Team/MOSS-Image-Base
base_model_relation: finetune
library_name: diffusers
pipeline_tag: text-to-image
tags:
- text-to-image
- moss-image
- juggernaut
- photorealistic
- cinematic
- photography
- full-finetune
- comfyui
- not-for-all-audiences
widget:
- text: "Portrait of a 23-year-old woman of mixed Black and Asian heritage with voluminous curly hair, wearing a mustard yellow knit sweater, standing in a field of tall dry grass. Backlit by a low setting sun, the hair glowing with a warm halo, lens flare across the frame, her face softly lit and dewy natural skin. 85mm lens at f/1.4, dreamy golden hour portrait photography."
  output:
    url: images/showcase/j017_s8017.jpg
- text: "A young woman with dark wavy hair standing in a dark room, her face and shoulders lit only by colorful light projected through a prism, a rainbow spectrum band falling across her eyes and cheekbone. Deep black surroundings, crisp dispersion edges, subtle dust in the air catching the beam, skin texture visible in the colored light. 85mm lens, fine-art experimental portrait photography."
  output:
    url: images/showcase/j029_s8029.jpg
- text: "Film still from a 1970s-style crime drama, two men in leather jackets talking in a smoky diner booth, cigarette smoke curling under a hanging lamp, rain-streaked window behind them with a red neon sign reading 'OPEN 24 HOURS'. Warm amber tones, film grain, soft halation around the lights, 35mm anamorphic look."
  output:
    url: images/showcase/j049_s8049.jpg
- text: "A glass of whiskey with a large ice cube on a dark wooden bar, backlit by a warm light so the amber liquid glows from within, light refracting through the cut crystal and casting golden caustics onto the bar surface. Condensation droplets on the glass, deep black background. 100mm macro, luxury product photography."
  output:
    url: images/showcase/j041_s8041.jpg
- text: "Studio beauty close-up of a 28-year-old Scandinavian woman with very fair skin, light freckles across her nose and pale strawberry blonde eyelashes, no makeup. Large softbox from above and a white reflector below, clean catchlights in her blue-grey eyes, realistic skin texture with fine pores and peach fuzz, no retouching. Seamless light grey backdrop, 100mm macro lens, ultra sharp, natural beauty campaign photography."
  output:
    url: images/showcase/j005_s8005.jpg
- text: "A football goalkeeper diving full stretch to save a shot, fingertips touching the ball, mud spraying from the grass, rain falling under floodlights at night. Frozen motion with 1/3200 second shutter, 400mm lens, dramatic sports photojournalism."
  output:
    url: images/showcase/j086_s8086.jpg
- text: "Editorial portrait of an older male model in his 60s with long white hair and a beard, wearing a black leather jacket and silver rings, sitting on a vintage motorcycle in an empty garage. Moody single-source light, rich textures of leather and skin, 50mm lens, rebellious menswear campaign photography."
  output:
    url: images/showcase/j096_s8096.jpg
- text: "A classic red 1960s Italian sports car parked on a cobblestone street in a small coastal town at golden hour, chrome details gleaming, reflections of the pastel houses in the glossy paint. Low angle three-quarter view, 35mm lens, automotive advertising photography."
  output:
    url: images/showcase/j122_s8122.jpg
- text: "Close portrait of a woman behind a sheet of rain-covered glass at night, colorful city lights behind her blurred into large circular bokeh in red, amber and blue, droplets on the glass in sharp focus partially obscuring her face. Melancholic mood, 85mm lens at f/1.2, cinematic night portrait."
  output:
    url: images/showcase/j040_s8040.jpg
- text: "Overhead food photograph of a rustic Neapolitan pizza margherita fresh from a wood-fired oven, blistered charred crust, bubbling mozzarella, bright red tomato sauce and fresh basil leaves, on a floured wooden board with a few scattered cherry tomatoes. Soft natural window light, appetizing textures, editorial food photography."
  output:
    url: images/showcase/j115_s8115.jpg
- text: "Cinematic still of a medieval knight in battered plate armor kneeling in a misty battlefield at dawn, his sword planted in the ground, smoke and fog drifting, banners torn in the wind behind him. Cold blue-grey palette with warm sunrise light catching the edge of his armor, epic fantasy film, shallow depth of field."
  output:
    url: images/showcase/j050_s8050.jpg
- text: "A young skateboarder doing an ollie over a set of concrete stairs in an urban plaza at golden hour, frozen mid-air, his shadow long on the ground, low angle from below with a fisheye lens. Warm backlight, motion in his shirt and hair, gritty texture of concrete, classic skate photography."
  output:
    url: images/showcase/j078_s8078.jpg
---

# Juggernaut Moss V1

> **A big thank you to [RunDiffusion](https://www.rundiffusion.com)! They sponsored the compute for this model. Without them Juggernaut Moss would not exist.**

![Juggernaut Moss V1](images/showcase/j017_s8017.jpg)

Juggernaut Moss is my full finetune of [MOSS-Image](https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base), made by me, **KandooAI**, the person behind the Juggernaut XL series. The goal was the same as always with Juggernaut: photography and cinematic images that look real, with natural skin, believable light and a modern film look, while the model can still do everything else.

> **This is Version 1.** It is my first finetune of a brand-new architecture, trained on a fairly small dataset. In my blind tests it clearly beats MOSS-Image Base, but it is not flawless. Hands, small text, large crowds and some art styles can still go wrong now and then. If you find weak spots, please tell me. That feedback goes straight into Version 2.

> **💼 I'm looking for a job!** I'm currently open to new opportunities, either a full-time position or long-term paid contract work in model training, finetuning and image generation. If you like what I build, reach out on **[LinkedIn](https://www.linkedin.com/in/david-turbanisch-174a4a268/)** or by email to **[KandooAI@web.de](mailto:KandooAI@web.de)**.

## Files

| File | Format | Size | Use |
|---|---|---|---|
| `juggernaut_moss_v1_bf16.safetensors` | BF16 single file (ComfyUI layout) | 10.2 GB | ComfyUI, best quality |
| `juggernaut_moss_v1_int8_convrot.safetensors` | int8 ConvRot (W8A8), same format as Comfy-Org's `moss_image_*_int8_convrot` files | 5.4 GB | ComfyUI, half the size, faster on most GPUs |
| `juggernaut_moss_v1_fp8_scaled.safetensors` | FP8 (E4M3, scaled) | 5.4 GB | ComfyUI, very close to BF16, works on any card |
| `juggernaut_moss_v1_w6a8.safetensors` | W6A8 (6-bit weights, ConvRot) | 4.5 GB | ComfyUI, smallest file that stays very close to BF16 |
| `juggernaut_moss_v1_nvfp4.safetensors` | NVFP4 | 3.3 GB | ComfyUI, for RTX 50 / Blackwell, see the note below |
| `juggernaut_moss_v1-Q8_0.gguf` | GGUF Q8_0 | 5.7 GB | ComfyUI with the MOSS GGUF nodes, practically the same as BF16 |
| `juggernaut_moss_v1-Q4_0.gguf` | GGUF Q4_0 | 3.3 GB | ComfyUI with the MOSS GGUF nodes, for very low VRAM, changes the image more |
| `model_index.json`, `transformer/`, `text_encoder/`, `tokenizer/`, `vae/`, `scheduler/`, `pipeline_moss_image.py` | Diffusers | ~28 GB | 🧨 diffusers |

Only the transformer was trained. The text encoder, tokenizer, VAE, scheduler and pipeline code in the Diffusers folders are the original ones from [MOSS-Image-SFT](https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT).

The int8 file was made from the BF16 file. The same quantizer reproduces Comfy-Org's official `moss_image_sft_int8_convrot.safetensors` bit for bit, so it loads in ComfyUI without any custom node. In a same-seed test it gives practically the same image as BF16.

**The smaller versions** (fp8, W6A8, NVFP4 and the two GGUFs) were added after the release. I render-tested every file with the same prompts and seeds against BF16. fp8, W6A8 and Q8_0 come out practically the same as BF16, Q4_0 and NVFP4 change the image noticeably more. A 4-bit ConvRot version didn't make the cut, it simply looked too bad. The safetensors files load with **Load Diffusion Model** in an up-to-date ComfyUI (I tested with ComfyUI from mid-November 2026, older versions may not know the newer formats yet).

**A note on NVFP4:** NVFP4 is made for RTX 50 / Blackwell cards, which run it natively and fast. On older cards ComfyUI has to unpack it on the fly, which works but is slow, so there fp8 or W6A8 is the better choice. It is also clearly the weakest of the smaller files: compositions drift further away from BF16, and fine textures can get a bit grainy, especially in dark scenes. Only use it if you really need the small file.

## Recommended settings

These are the settings I recommend:

- **Sampler:** Euler (flow matching), **30 steps**. Anything from 25 to 50 steps works fine. 25 can be a little too low now and then (small details or text go missing), and 50 sometimes overdoes it and changes the composition. Below 25, details start to go missing.
- **CFG:** 3
- **Shift:** 5
- **Skip layer guidance:** layer 22 on the negative branch (the official MOSS default)
- **Resolution:** around 2 megapixels, for example 1536x1536, 1344x1792, 1792x1344 or 2048x1152. MOSS-Image is at its best between 1.5K and 2K. 1024x1024 works, but looks noticeably weaker.
- **Negative prompt for photos:** `worst quality, low quality, blurry, jpeg artifacts, watermark, signature, text artifacts, deformed hands, extra fingers, bad anatomy, distorted face, plastic skin, oversaturated, cartoon, cgi, 3d render`
- **Negative prompt for art styles:** the same, but **without** `cartoon, cgi, 3d render`. Otherwise you are fighting the style you asked for.

## How to prompt

**Prompting guide (PDF):** [Juggernaut_Moss_Prompting_Guide.pdf](https://huggingface.co/Kandoo/Juggernaut-Moss/blob/main/Juggernaut_Moss_Prompting_Guide.pdf). 24 pages on how I captioned the dataset, how to build a prompt step by step with the same seed, why vague prompts end up with made-up text, camera angles, light, camera models and the look, and which words the model knows best. It covers Juggernaut Moss and the Turbo. Below is the short version.

Juggernaut Moss was trained on natural-language captions in three lengths: short, medium and long. Short prompts work, but the long ones give you control, and every long caption follows the same order. Write your prompt in that order and you are basically writing a caption the model has seen over and over in training:

1. **Image type:** "A professional photograph of …", "A film still …", "A smartphone snapshot of …". This alone already changes a lot.
2. **Subject:** who or what, with age, face, hair, clothes, pose, expression and where they look.
3. **Surroundings:** what is actually there, in front, in the middle and behind. Not just "harbor background".
4. **Light and colors:** where the light comes from and what it does, for example "soft window light from the left, a gentle falloff into shadow on the right side of his face". Then the colors: "The color palette is muted blues and greys …".
5. **Camera and framing:** shot size, angle, lens and what is sharp. Skip this and you mostly get a centered front view. "A medium shot photograph of …", "The shot is taken from a low angle, looking up at her.", or for an off-center image "An off-center photograph of … She stands at the far left edge of the frame."
6. **Text in the image:** every word in quotes, plus where it is and what it looks like, for example `a neon sign that reads "OPEN LATE" in pink letters`.
7. **The look (optional):** one sentence about the overall look at the end. Color and tone work really well: "The image has a matte look with soft, faded colors.", "The image has a vintage look, like a photo from the 1970s, with warm faded colors and grain.", "The image is high contrast with deep blacks and bright highlights." or "The color grading is teal and orange, like a modern movie." Grain and sharpness sentences only make a small difference.

Start small, keep the seed fixed and add one block at a time. That way you see what each part changes. For photos use the photo negative prompt from above, for art styles the one without `cartoon, cgi, 3d render`.

A few things I learned while testing (all shown with images in the guide):

- **Whatever you leave out, the model makes up.** Vague prompts get random signs and gibberish text. "There is no text in the image" does not help. Describe what is there instead, every sign, label and cover, and say "These are the only texts in the image."
- **Whatever you mention ends up in the image.** Describe the shoes and you get a full-body shot. "Her legs are out of the frame" brings the legs back. Describe a face in detail and it won't become a silhouette.
- **The rest of the prompt has to fit the image type.** No color words for black and white. For illustrations and paintings, describe the style itself (outlines, flat colors, brush strokes) and leave out camera words, otherwise it turns back into a photo.
- **Light has to make sense in the scene.** Say where it comes from (a window, a lamp on the table, a neon sign outside). A studio softbox in a cafe just gets ignored.
- **Sharp background:** Moss loves shallow depth of field. Start with "Photo taken with a smartphone ultra-wide camera, everything sharp from front to back." or end with "Shot with a 24mm wide-angle lens at f/11, deep depth of field, everything from the foreground to the far background in sharp focus."
- **Camera models** ("Shot with a Canon EOS 6D, 50mm lens at f/1.8.") are in a lot of the captions, but in my tests they barely changed anything. Not even f/11 gives you a sharp background on its own. You can leave them out.
- **Quality tags** like "masterpiece, best quality, 8k" do pretty much nothing. **Tag lists** work, but sentences give you more control.

Example (the fisherman from the guide, built up in seven steps there):

```
A professional photograph of an old fisherman. He is in his seventies, with a weathered, sun-tanned
face, a short white beard and a navy wool cap. He wears a yellow oilskin jacket and looks straight into
the camera with a calm expression. He stands on a wooden pier in a small harbor. Behind him are colorful
wooden fishing boats, stacked lobster traps and a row of white houses along the quay. Overcast morning
light, soft and even, with a light drizzle. The color palette is muted blues and greys, broken by the
bright yellow of his jacket. Close-up shot at eye level with a 50mm lens, sharp focus on his face with
visible pores and fine wrinkles, the harbor behind him still clearly recognizable. One of the boats
behind him has the name "MARIE-LOU" painted in white letters on its blue hull.
```

## Usage

**ComfyUI:** put one of the `.safetensors` files from the top level of this repo into `ComfyUI/models/diffusion_models/` and load it with **Load Diffusion Model**. You also need the text encoder and the VAE from [Comfy-Org/MOSS-Image](https://huggingface.co/Comfy-Org/MOSS-Image):

- `text_encoders/qwen3.5_9b_bf16.safetensors`, or the smaller `qwen3.5_9b_w4a8_gptq.safetensors`, goes into `models/text_encoders/`. Load it with **Load CLIP**, type `moss_image`.
- `vae/flux2-vae_small.safetensors` goes into `models/vae/`.

Any MOSS-Image workflow works. Just swap in the Juggernaut Moss file.

**GGUF:** the GGUF files use the MOSS layout of the community MOSS GGUF nodes. You need [city96/ComfyUI-GGUF](https://github.com/city96/ComfyUI-GGUF), the official [OpenMOSS ComfyUI nodes](https://github.com/OpenMOSS/MOSS-Image/tree/main/comfyui) and [RealRebelAI/ComfyUI-MOSS-GGUF](https://github.com/RealRebelAI/ComfyUI-MOSS-GGUF). Load the file with **MOSS-Image GGUF / BF16 Transformer (Rebel)**, the text encoder with **MOSS-Image Qwen3.5 Encoder (Rebel)** and the VAE with **MOSS-Image VAE (Rebel)**, and put a **ModelSamplingSD3** node with shift 5 between the model and the sampler. Without it the images come out dark and washed out. Everything else stays the same. 

**Diffusers:** this follows the official MOSS-Image quick start (`pip install "diffusers>=0.38" "transformers>=5.3" "accelerate>=1.10"`):

```python
import torch
from diffusers import DiffusionPipeline

pipe = DiffusionPipeline.from_pretrained(
    "Kandoo/Juggernaut-Moss",
    custom_pipeline="pipeline_moss_image",
    trust_remote_code=True,
    torch_dtype={"default": torch.bfloat16, "vae": torch.float32},
)
pipe.scheduler = type(pipe.scheduler).from_config(pipe.scheduler.config)
pipe.to("cuda")

image = pipe(
    "Cinematic film still of a female detective in a beige trench coat standing in the rain on a dark city "
    "rooftop at night, looking out over glowing skyscrapers, her face lit by a red neon sign, anamorphic look, "
    "teal and orange color grade, neo-noir thriller atmosphere.",
    negative_prompt="worst quality, low quality, blurry, jpeg artifacts, watermark, deformed hands, plastic skin",
    height=1152,
    width=2048,
    num_inference_steps=30,
    guidance_scale=3.0,
    uncond_skip_layers=[22],
    generator=torch.Generator("cpu").manual_seed(42),
).images[0]
image.save("juggernaut_moss.png")
```

## How it was made

- **Base:** MOSS-Image Base, a full finetune of the transformer (no LoRA).
- **Data:** more than 20,000 images: my own hand-picked photography and cinematic stills 
- **Captions:** every image has natural-language captions in a short, a medium and a long version, so the model handles both quick and very detailed prompts.
- **Training:** 1024 px buckets (about 1 megapixel, the same as MOSS-Image's final training stage), learning rate 6e-6 with a cosine schedule, an effective batch size of about 64 images, 6 epochs on a single GPU on RunPod.
- **Checkpoint selection:** I trained for 6 epochs, rendered a checkpoint at every 0.6 epochs from epoch 3 onward and picked the release in blind tests. The best results came at about 4 to 5 epochs. After that, hands and text started to get worse.

## Blind test

Every decision for this model was made in blind tests: random left/right order, no labels, and you pick the better image or "equally good". In the final round, Juggernaut Moss V1 was tested against MOSS-Image Base on new showcase prompts with the same seeds and settings:

| | Share of all comparisons |
|---|---|
| **Juggernaut Moss V1 wins** | **73 %** |
| MOSS-Image Base wins | 18 % |
| Equally good | 9 % |

Leaving out the ties, Juggernaut Moss won **80 %** of the comparisons. It won in almost every category, with the biggest margins in portraits, cinematic, text, street and sports. Landscapes and architecture came out about even.

## Known limitations (V1)

- **Hands:** much better than before, but not perfect. Complex hand poses and hands holding small objects can still fail.
- **Text:** short words and signs usually work if you spell them out in quotes. Long sentences and very small text are still unreliable.
- **Crowds and groups:** faces in the background of large groups can get mushy.
- **Landscapes and architecture:** about the same level as Base. The training focused on people, light and cinematic scenes.
- **Art styles:** most styles work, but the model leans toward photography. Name the style clearly and use the art-style negative prompt.
- **Low resolution:** at 1024x1024 the images look clearly weaker than at about 2 MP.

## Content notice

The base model can still produce nudity, and Juggernaut Moss has not removed that ability. That is why this repo is tagged `not-for-all-audiences`. Use the model responsibly and within the law.

## Showcase

All images were made with the BF16 model and the settings above (at 50 steps), one seed per prompt, no upscaling and no inpainting. I picked them from a set of 200 showcase renders.

| | | |
|---|---|---|
| ![j005](images/showcase/j005_s8005.jpg) | ![j012](images/showcase/j012_s8012.jpg) | ![j014](images/showcase/j014_s8014.jpg) |
| ![j017](images/showcase/j017_s8017.jpg) | ![j019](images/showcase/j019_s8019.jpg) | ![j023](images/showcase/j023_s8023.jpg) |
| ![j029](images/showcase/j029_s8029.jpg) | ![j040](images/showcase/j040_s8040.jpg) | ![j041](images/showcase/j041_s8041.jpg) |
| ![j043](images/showcase/j043_s8043.jpg) | ![j049](images/showcase/j049_s8049.jpg) | ![j050](images/showcase/j050_s8050.jpg) |
| ![j078](images/showcase/j078_s8078.jpg) | ![j080](images/showcase/j080_s8080.jpg) | ![j086](images/showcase/j086_s8086.jpg) |
| ![j087](images/showcase/j087_s8087.jpg) | ![j094](images/showcase/j094_s8094.jpg) | ![j096](images/showcase/j096_s8096.jpg) |
| ![j098](images/showcase/j098_s8098.jpg) | ![j099](images/showcase/j099_s8099.jpg) | ![j115](images/showcase/j115_s8115.jpg) |
| ![j119](images/showcase/j119_s8119.jpg) | ![j122](images/showcase/j122_s8122.jpg) | ![j125](images/showcase/j125_s8125.jpg) |

## MOSS-Image Base vs. Juggernaut Moss

Same prompt, same seed, same settings. MOSS-Image Base is on the left, Juggernaut Moss on the right.

![001_sp01](images/comparison_base_vs_juggernaut_moss/001_sp01.jpg)

![002_sp02](images/comparison_base_vs_juggernaut_moss/002_sp02.jpg)

![003_sp03](images/comparison_base_vs_juggernaut_moss/003_sp03.jpg)

![008_sp08](images/comparison_base_vs_juggernaut_moss/008_sp08.jpg)

![026_sg12](images/comparison_base_vs_juggernaut_moss/026_sg12.jpg)

![036_sc10](images/comparison_base_vs_juggernaut_moss/036_sc10.jpg)

![038_sc12](images/comparison_base_vs_juggernaut_moss/038_sc12.jpg)

![042_st04](images/comparison_base_vs_juggernaut_moss/042_st04.jpg)

![043_st05](images/comparison_base_vs_juggernaut_moss/043_st05.jpg)

![044_st06](images/comparison_base_vs_juggernaut_moss/044_st06.jpg)

![047_st09](images/comparison_base_vs_juggernaut_moss/047_st09.jpg)

![050_sa02](images/comparison_base_vs_juggernaut_moss/050_sa02.jpg)

![053_sa05](images/comparison_base_vs_juggernaut_moss/053_sa05.jpg)

![076_sh04](images/comparison_base_vs_juggernaut_moss/076_sh04.jpg)

![077_sh05](images/comparison_base_vs_juggernaut_moss/077_sh05.jpg)

![089_sf05](images/comparison_base_vs_juggernaut_moss/089_sf05.jpg)

![091_si02](images/comparison_base_vs_juggernaut_moss/091_si02.jpg)

![094_so01](images/comparison_base_vs_juggernaut_moss/094_so01.jpg)

![096_so03](images/comparison_base_vs_juggernaut_moss/096_so03.jpg)

![098_sr02](images/comparison_base_vs_juggernaut_moss/098_sr02.jpg)

![099_sv01](images/comparison_base_vs_juggernaut_moss/099_sv01.jpg)

## License

[Apache License 2.0](LICENSE), the same as MOSS-Image. You can use the model and its outputs commercially. The bundled text encoder, VAE, tokenizer and pipeline code come from [OpenMOSS-Team/MOSS-Image-SFT](https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT) and are also under Apache 2.0.

## Credits

- **[RunDiffusion](https://www.rundiffusion.com)** for sponsoring the compute.
- The **OpenMOSS team** for MOSS-Image Base and SFT.
- **Comfy-Org** for the ComfyUI integration and the int8 ConvRot format, and **lodestones** ([Kromoss](https://huggingface.co/lodestones/Kromoss)) for the open-source ConvRot quantizer.
- **KohakuMossTrainer**, which this model was trained with.


## Contact

**KandooAI**, here on Hugging Face: [huggingface.co/Kandoo](https://huggingface.co/Kandoo)

Job offers and collaborations: [LinkedIn](https://www.linkedin.com/in/david-turbanisch-174a4a268/) or [KandooAI@web.de](mailto:KandooAI@web.de)
