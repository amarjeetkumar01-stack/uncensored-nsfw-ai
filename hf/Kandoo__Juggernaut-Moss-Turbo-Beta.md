---
license: apache-2.0
base_model: Kandoo/Juggernaut-Moss
base_model_relation: merge
library_name: diffusers
pipeline_tag: text-to-image
tags:
- text-to-image
- moss-image
- juggernaut
- dmd2
- distillation
- turbo
- few-step
- photography
- cinematic
- comfyui
- not-for-all-audiences
widget:
- text: "Close-up photograph taken from slightly above and to the side of a young woman crouching in a dark forest at night, terrified, looking up and over her shoulder toward a sound in the trees. The only light is her small flashlight held low in her trembling hand, lighting her face from below and to the side, leaving half of her face in shadow. Her eyes are wide, her lips parted, wet strands of brown hair stick to her forehead, and her breath fogs in the cold air. Dark tree trunks and ferns fade into black around her. 35mm lens, high film grain, the look of a still from a 1990s thriller, natural and unpolished."
  output:
    url: images/showcase/ce03_2_s247305.jpg
- text: "A cinematic film still of a street musician in his forties playing the saxophone alone under a stone bridge at night, eyes closed, cheeks puffed, completely lost in the music. He wears a long dark coat and a knitted grey hat, and an open saxophone case at his feet holds a few coins and a handwritten cardboard sign reading \"THANK YOU\". The wet cobblestones reflect the warm light of a single street lamp, and mist drifts over the river behind him. The shot is a medium shot taken from a low angle in three-quarter profile. The lighting is low-key, with warm orange light from the lamp on one side of his face and cool blue light from the river on the other. The color palette is dominated by deep blues, warm amber and black. The image has a fine film grain and soft halation around the light sources. Shot with a Sony ILCE-7M3, 35mm lens at f/1.4."
  output:
    url: images/showcase/ds14_2_s251416.jpg
- text: "Powerful low-angle shot of a Maori man performing a haka on a black sand beach under a stormy sky, his eyes wide, tongue out, one fist striking his chest and his thighs slapped red. His face carries a traditional ta moko tattoo, and he wears a woven flax piupiu skirt around his waist, the strands swinging with his movement. Behind him, a line of other performers in the same pose, dark waves crashing against volcanic rocks. Dramatic side light breaking through the clouds, 24mm lens, glistening skin, fierce pride, respect and power. Sea spray drifts across the beach, his feet are planted wide in the black sand, and his chest heaves with the force of the chant."
  output:
    url: images/showcase/ph27_1_s246728.jpg
- text: "An astronaut in a scuffed white exploration suit stands at the edge of a bioluminescent alien jungle at night on a distant planet, helmet lamp off, gazing upward in wonder. Towering plants with translucent stems glow in cyan, violet and soft green, giant mushroom-like canopies pulse with light, and floating spores drift like fireflies through the humid air. A reflective pond in the foreground mirrors the glowing flora. Two moons hang in a purple sky beyond the canopy, and strange long-necked creatures silhouette between the trees. The astronaut's visor reflects the luminous jungle. Cinematic wide composition, deep shadows, magical color palette, incredible detail in the alien foliage and suit fabric."
  output:
    url: images/showcase/sc22_2_s245224.jpg
- text: "A film still captures a woman in her thirties driving alone at night, seen from the passenger seat, her face lit by the green glow of the dashboard and the passing orange streetlights that slide across her features. She looks ahead with a tired, worried expression, one hand on the steering wheel and the other resting near her mouth. Rain streaks the windshield, and the blurred red tail lights of the cars ahead glow through the drops. The shot is a medium close-up taken from the passenger side at a three-quarter angle. The lighting is low and moody, with alternating warm and cool light across her face. The color palette is dominated by deep teal, warm orange and black. The image has a fine film grain, soft halation around the lights and a shallow depth of field. Shot with a Sony ILCE-7M3, 35mm lens at f/1.4."
  output:
    url: images/showcase/ds19_2_s251921.jpg
- text: "Quiet science fiction scene in rural Japan: a weathered giant bipedal mech robot kneels in a flooded rice paddy at sunrise, its olive-green armor plates scratched and rusting, with the stenciled code \"KM-07\" on its shoulder. Moss and small plants grow in the joints, and a flock of white egrets rests on its outstretched arm. Two elderly farmers in straw hats plant rice seedlings in the water nearby, completely unbothered by the machine. Low mist floats over the paddies, and the glassy water reflects the mech, the farmers and the pink-orange sky. Rolling green hills and a small wooden farmhouse in the background. Peaceful, nostalgic, cinematic wide shot, soft natural light, detailed textures."
  output:
    url: images/showcase/sc24_2_s245426.jpg
- text: "Wide western film still at golden hour on the dusty main street of a frontier town: two gunslingers face each other forty paces apart, long shadows stretching across the dirt between them. The one in the foreground is seen from behind, duster coat flapping, hand hovering above a holstered revolver. The opponent in a black hat stands under a wooden sign reading \"SILVER CREEK SALOON\", next to a weathered building with a painted facade reading \"BANK\" and a hitching post with a nervous horse. Tumbleweed rolls past, townsfolk peek from behind swinging doors, and dust glows orange in the low sun. Anamorphic widescreen, rich warm tones, film grain, classic tension."
  output:
    url: images/showcase/sc13_2_s244315.jpg
- text: "A professional food photograph of a dozen fresh oysters on crushed ice on a round metal tray, each shell opened to show the glossy, briny meat inside. Lemon halves wrapped in muslin, a small bowl of mignonette sauce and a sprig of parsley sit in the center, and a glass of white wine stands in the soft background. Tiny droplets of water cling to the shells and the ice. The shot is a close-up taken from a high angle at forty-five degrees. The lighting is soft, cool daylight from a window, with crisp highlights on the wet shells and ice. The color palette is dominated by cool silvers, pale greys and fresh yellow accents. The depth of field is shallow, keeping the front oysters in sharp focus. The image is sharp with high clarity and no visible grain or noise. Shot with a Nikon D850, 60mm lens at f/4."
  output:
    url: images/showcase/ds42_2_s254244.jpg
---

# Juggernaut Moss Turbo (Beta)

> **A big thank you to [RunDiffusion](https://www.rundiffusion.com)!** They sponsored the compute for Juggernaut Moss, the model this Turbo is built on. Without them none of this would exist.

![Juggernaut Moss Turbo Beta](images/juggernaut_moss_turbo_beta.jpg)

Juggernaut Moss Turbo is [Juggernaut Moss](https://huggingface.co/Kandoo/Juggernaut-Moss) with my own DMD2 turbo LoRA baked in. It makes images in **6 steps at CFG 1** instead of 30 steps at CFG 3. On my RTX A4500 a 1344x1792 image takes about 11 seconds instead of more than a minute. I didn't want to use one of the existing speed LoRAs. I wanted one made specifically for Juggernaut Moss, so I trained it myself. If you'd rather load it as a LoRA on top of Juggernaut Moss, you can find it here: [Juggernaut Moss DMD2 LoRA (Beta)](https://huggingface.co/Kandoo/Juggernaut-Moss-DMD2-LoRA-Beta).

> **This is a Beta.** The results are close to the full model, but the Turbo has its own character: it picks safer compositions and gives less variety between seeds. The next version will be trained on BF16 and I'm already working on improvements. If you find weak spots, please tell me.

> **💼 I'm looking for a job!** I'm currently open to new opportunities, either a full-time position or long-term paid contract work in model training, finetuning and image generation. If you like what I build, reach out on **[LinkedIn](https://www.linkedin.com/in/david-turbanisch-174a4a268/)** or by email to **[KandooAI@web.de](mailto:KandooAI@web.de)**.

## Files

| File | Format | Size | Use |
|---|---|---|---|
| `juggernaut_moss_turbo_v1_int8_convrot.safetensors` | int8 ConvRot (W8A8), same format as Comfy-Org's `moss_image_*_int8_convrot` files | 5.4 GB | ComfyUI, **recommended** |
| `juggernaut_moss_turbo_v1_bf16.safetensors` | BF16 single file (ComfyUI layout) | 10.2 GB | ComfyUI, experimental (see below) |
| `juggernaut_moss_turbo_v1_fp8_scaled.safetensors` | FP8 (E4M3, scaled) | 5.4 GB | ComfyUI, very close to BF16, works on any card |
| `juggernaut_moss_turbo_v1_w6a8.safetensors` | W6A8 (6-bit weights, ConvRot) | 4.5 GB | ComfyUI, smallest file that stays very close to BF16 |
| `juggernaut_moss_turbo_v1_nvfp4.safetensors` | NVFP4 | 3.3 GB | ComfyUI, for RTX 50 / Blackwell, see the note below |
| `juggernaut_moss_turbo_v1-Q8_0.gguf` | GGUF Q8_0 | 5.7 GB | ComfyUI with the MOSS GGUF nodes, practically the same as BF16 |
| `juggernaut_moss_turbo_v1-Q4_0.gguf` | GGUF Q4_0 | 3.3 GB | ComfyUI with the MOSS GGUF nodes, for very low VRAM, changes the image more |
| `model_index.json`, `transformer/`, `text_encoder/`, `tokenizer/`, `vae/`, `scheduler/`, `pipeline_moss_image.py` | Diffusers | ~28 GB | 🧨 diffusers |
| `workflows/Juggernaut_Moss_Turbo_int8.json` | ComfyUI workflow | | drag it into ComfyUI |

**int8 or BF16?** The turbo LoRA was trained on the int8 version of Juggernaut Moss, and the int8 Turbo is the version I tested the most. In my tests it was also the better one: the BF16 Turbo made more mistakes (an extra limb here, a missing hand there) and is slower. So for this Beta, int8 is the recommendation. The BF16 file is there for everyone who needs it, and the next version will be trained on BF16 so both are equally good.

**The smaller versions** (fp8, W6A8, NVFP4 and the two GGUFs) were added after the release. I render-tested every file with the same prompts and seeds against BF16. fp8, W6A8 and Q8_0 come out practically the same as BF16, Q4_0 and NVFP4 change the image noticeably more. A 4-bit ConvRot version didn't make the cut, it simply looked too bad. The safetensors files load with **Load Diffusion Model** in an up-to-date ComfyUI (I tested with ComfyUI from mid-November 2026, older versions may not know the newer formats yet).

**A note on NVFP4:** NVFP4 is made for RTX 50 / Blackwell cards, which run it natively and fast. On older cards ComfyUI has to unpack it on the fly, which works but is slow, so there fp8 or W6A8 is the better choice. It is also clearly the weakest of the smaller files: compositions drift further away from BF16, and fine textures can get a bit grainy, especially in dark scenes. Only use it if you really need the small file.

Only the transformer is new. The text encoder, tokenizer, VAE, scheduler and pipeline code in the Diffusers folders are the original ones from [MOSS-Image-SFT](https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT), the same as in Juggernaut Moss.

## Recommended settings

- **Steps:** **6**. Use **7** for complex scenes with several people or hands doing something. Anything from 4 to 8 works. 8 doesn't bring anything over 7.
- **CFG:** **1**. The negative prompt is ignored at CFG 1, so leave it empty.
- **Sampler:** **euler_ancestral / simple**. In my blind tests **dpmpp_sde / beta** was just as good, but it takes twice as long. Avoid the **karras** scheduler (blurry) and **dpmpp_2m** with normal or beta (burnt).
- **Resolution:** about 1.5 to 2.4 megapixels, for example 1344x1792, 1536x1536, 1792x1344 or 1920x1088.

## How to prompt

**Prompting guide (PDF):** [Juggernaut_Moss_Prompting_Guide.pdf](https://huggingface.co/Kandoo/Juggernaut-Moss-Turbo-Beta/blob/main/Juggernaut_Moss_Prompting_Guide.pdf). 24 pages on how I captioned the dataset, how to build a prompt step by step with the same seed, why vague prompts end up with made-up text, camera angles, light, camera models and the look, and which words the model knows best. It covers Juggernaut Moss and the Turbo. Below is the short version.

Juggernaut Moss was trained on natural-language captions in three lengths: short, medium and long. Short prompts work, but the long ones give you control, and every long caption follows the same order. Write your prompt in that order and you are basically writing a caption the model has seen over and over in training:

1. **Image type:** "A professional photograph of …", "A film still …", "A smartphone snapshot of …". This alone already changes a lot.
2. **Subject:** who or what, with age, face, hair, clothes, pose, expression and where they look.
3. **Surroundings:** what is actually there, in front, in the middle and behind. Not just "harbor background".
4. **Light and colors:** where the light comes from and what it does, for example "soft window light from the left, a gentle falloff into shadow on the right side of his face". Then the colors: "The color palette is muted blues and greys …".
5. **Camera and framing:** shot size, angle, lens and what is sharp. Skip this and you mostly get a centered front view. "A medium shot photograph of …", "The shot is taken from a low angle, looking up at her.", or for an off-center image "An off-center photograph of … She stands at the far left edge of the frame."
6. **Text in the image:** every word in quotes, plus where it is and what it looks like, for example `a neon sign that reads "OPEN LATE" in pink letters`.
7. **The look (optional):** one sentence about the overall look at the end. Color and tone work really well: "The image has a matte look with soft, faded colors.", "The image has a vintage look, like a photo from the 1970s, with warm faded colors and grain.", "The image is high contrast with deep blacks and bright highlights." or "The color grading is teal and orange, like a modern movie." Grain and sharpness sentences only make a small difference.

Start small, keep the seed fixed and add one block at a time. That way you see what each part changes. The negative prompt is ignored at CFG 1, so everything has to go into the positive prompt.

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

**ComfyUI:** put `juggernaut_moss_turbo_v1_int8_convrot.safetensors` into `ComfyUI/models/diffusion_models/` and load it with **Load Diffusion Model**, or just drag `workflows/Juggernaut_Moss_Turbo_int8.json` into ComfyUI. You also need the text encoder and the VAE from [Comfy-Org/MOSS-Image](https://huggingface.co/Comfy-Org/MOSS-Image):

- `text_encoders/qwen3.5_9b_int8_convrot.safetensors` (or the bf16 / w4a8_gptq version) goes into `models/text_encoders/`. Load it with **Load CLIP**, type `moss_image`.
- `vae/flux2-vae_small.safetensors` goes into `models/vae/`.

**GGUF:** the GGUF files use the MOSS layout of the community MOSS GGUF nodes. You need [city96/ComfyUI-GGUF](https://github.com/city96/ComfyUI-GGUF), the official [OpenMOSS ComfyUI nodes](https://github.com/OpenMOSS/MOSS-Image/tree/main/comfyui) and [RealRebelAI/ComfyUI-MOSS-GGUF](https://github.com/RealRebelAI/ComfyUI-MOSS-GGUF). Load the file with **MOSS-Image GGUF / BF16 Transformer (Rebel)**, the text encoder with **MOSS-Image Qwen3.5 Encoder (Rebel)** and the VAE with **MOSS-Image VAE (Rebel)**, and put a **ModelSamplingSD3** node with shift 5 between the model and the sampler. Without it the images come out dark and washed out. Everything else stays the same. Keep the Turbo settings: 6 steps, CFG 1, euler_ancestral / simple.

**Diffusers:** this follows the official MOSS-Image quick start (`pip install "diffusers>=0.38" "transformers>=5.3" "accelerate>=1.10"`):

```python
import torch
from diffusers import DiffusionPipeline

pipe = DiffusionPipeline.from_pretrained(
    "Kandoo/Juggernaut-Moss-Turbo-Beta",
    custom_pipeline="pipeline_moss_image",
    trust_remote_code=True,
    torch_dtype={"default": torch.bfloat16, "vae": torch.float32},
)
pipe.scheduler = type(pipe.scheduler).from_config(pipe.scheduler.config)
pipe.to("cuda")

image = pipe(
    "A cinematic film still of a female detective in a beige trench coat standing in the rain on a dark "
    "city rooftop at night, looking out over glowing skyscrapers, her face lit by a red neon sign that "
    "reads \"HOTEL\". The shot is a medium shot taken from a low angle. The image has a fine film grain.",
    height=1792,
    width=1344,
    num_inference_steps=6,
    guidance_scale=1.0,
    generator=torch.Generator("cpu").manual_seed(42),
).images[0]
image.save("juggernaut_moss_turbo.png")
```

## How it was made

- **Turbo LoRA:** trained with [DMD2](https://arxiv.org/abs/2405.14867) (improved Distribution Matching Distillation) plus an extra GAN loss on real photos, with Juggernaut Moss V1 as the teacher. Every candidate checkpoint went through extensive blind tests against the others, and the release is the one that won them.
- **Merge:** the LoRA was baked into the BF16 weights of Juggernaut Moss V1 at strength 1.0, tensor by tensor, and checked against the original weights.
- **int8:** made from the BF16 Turbo with the same ConvRot quantizer as Juggernaut Moss V1. It has exactly the same layout as the official int8 files, so it loads in ComfyUI without any custom node.
- **Smaller versions:** fp8, W6A8 and NVFP4 were made from the BF16 Turbo with Comfy-Org's comfy-kitchen quantizers in the official ComfyUI format, the GGUFs from the Diffusers transformer. Every file was render-tested against BF16 with the same prompts and seeds.
- **Sampler:** I tested all common sampler and scheduler combinations and narrowed them down in several rounds of blind tests. euler_ancestral and dpmpp_sde ended up on the same level, so euler_ancestral is the recommendation because it is twice as fast.

## Known limitations (Beta)

- **Seed variety:** different seeds give more similar images than with the full model. Change the prompt if you want a different composition.
- **Safe compositions:** the Turbo likes centered, front-facing compositions. Describe the camera angle if you want something else.
- **Complex scenes:** now and then an extra hand or limb shows up in busy scenes. 7 steps helps.
- **Mirrors and reflections** are still hard, just like with the full model.
- **BF16:** see above, int8 is the better choice for this Beta.

## Content notice

MOSS-Image can produce nudity, and neither Juggernaut Moss nor the Turbo removes that ability. That is why this repo is tagged `not-for-all-audiences`. Use it responsibly and within the law.

## Showcase

All images were made with the int8 Turbo, 6 steps, CFG 1, euler_ancestral / simple, one seed per prompt, no upscaling and no inpainting. I picked them from several hundred renders. The prompts and seeds are in [`images/showcase/PROMPTS.txt`](images/showcase/PROMPTS.txt).

| | | |
|---|---|---|
| ![ce03_2](images/showcase/ce03_2_s247305.jpg) | ![ce09_2](images/showcase/ce09_2_s247911.jpg) | ![ce11_1](images/showcase/ce11_1_s248112.jpg) |
| ![ce15_2](images/showcase/ce15_2_s248517.jpg) | ![ce20_1](images/showcase/ce20_1_s249021.jpg) | ![ds03_2](images/showcase/ds03_2_s250305.jpg) |
| ![ds04_1](images/showcase/ds04_1_s250405.jpg) | ![ds06_2](images/showcase/ds06_2_s250608.jpg) | ![ds13_2](images/showcase/ds13_2_s251315.jpg) |
| ![ds14_2](images/showcase/ds14_2_s251416.jpg) | ![ds18_1](images/showcase/ds18_1_s251819.jpg) | ![ds19_2](images/showcase/ds19_2_s251921.jpg) |
| ![ds23_2](images/showcase/ds23_2_s252325.jpg) | ![ds30_1](images/showcase/ds30_1_s253031.jpg) | ![ds42_2](images/showcase/ds42_2_s254244.jpg) |
| ![ds46_2](images/showcase/ds46_2_s254648.jpg) | ![ph05_2](images/showcase/ph05_2_s244507.jpg) | ![ph15_1](images/showcase/ph15_1_s245516.jpg) |
| ![ph27_1](images/showcase/ph27_1_s246728.jpg) | ![ph29_2](images/showcase/ph29_2_s246931.jpg) | ![ph41_1](images/showcase/ph41_1_s248142.jpg) |
| ![sc13_2](images/showcase/sc13_2_s244315.jpg) | ![sc14_1](images/showcase/sc14_1_s244415.jpg) | ![sc17_1](images/showcase/sc17_1_s244718.jpg) |
| ![sc22_2](images/showcase/sc22_2_s245224.jpg) | ![sc23_1](images/showcase/sc23_1_s245324.jpg) | ![sc24_2](images/showcase/sc24_2_s245426.jpg) |
| ![sc25_1](images/showcase/sc25_1_s245526.jpg) | ![sc28_1](images/showcase/sc28_1_s245829.jpg) | ![sc30_2](images/showcase/sc30_2_s246032.jpg) |
| ![sc39_1](images/showcase/sc39_1_s246940.jpg) | ![sc42_2](images/showcase/sc42_2_s247244.jpg) |  |

## License

[Apache License 2.0](LICENSE), the same as Juggernaut Moss and MOSS-Image. You can use the model and its outputs commercially. The bundled text encoder, VAE, tokenizer and pipeline code come from [OpenMOSS-Team/MOSS-Image-SFT](https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT) and are also under Apache 2.0.

## Credits

- **[RunDiffusion](https://www.rundiffusion.com)** for sponsoring the compute for Juggernaut Moss.
- The **OpenMOSS team** for MOSS-Image.
- **Comfy-Org** for the ComfyUI integration and the int8 ConvRot format, and **lodestones** ([Kromoss](https://huggingface.co/lodestones/Kromoss)) for the open-source ConvRot quantizer.
- **Tianwei Yin et al.** for [DMD2](https://arxiv.org/abs/2405.14867).

## Contact

**KandooAI**, here on Hugging Face: [huggingface.co/Kandoo](https://huggingface.co/Kandoo)

Job offers and collaborations: [LinkedIn](https://www.linkedin.com/in/david-turbanisch-174a4a268/) or [KandooAI@web.de](mailto:KandooAI@web.de)
