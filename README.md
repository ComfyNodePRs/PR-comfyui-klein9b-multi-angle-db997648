# comfyui-klein9b-multi-angle

ComfyUI custom-node pack with five chainable prompt selectors:

- **Camera Angle Selector** — `Change camera angle to {direction} {vertical_angle} shot {shot_size}`
- **Camera Type Selector** — `Change camera type to {camera_type}`
- **Facial Expression Selector** — `Change facial expression to {expression}`
- **Lighting Selector** — `Change lighting to {lighting}`
- **Pose Selector** — `Change pose to {pose}`

Each node outputs a single `prompt` (STRING) and accepts an optional upstream `previous_prompt`, so you can daisy-chain them.

## Install

Copy or symlink this folder into `ComfyUI/custom_nodes/`:

```
ComfyUI/custom_nodes/comfyui-klein9b-multi-angle/
```

Restart ComfyUI. Camera Angle and Camera Type live under `prompt/camera`; Facial Expression and Pose under `prompt/character`; Lighting under `prompt/scene`.

## Common inputs

| Input | Default | Notes |
|---|---|---|
| `prefix` | varies | text prepended to the body |
| `separator` | `, ` | inserted between previous and own clauses when chained |
| `seed` | `0` | seeds the RNG when any COMBO is `random` |
| `previous_prompt` *(optional)* | — | connect from another selector to chain |

Setting any COMBO to `random` samples from that node's choices using `random.Random(seed)`. Toggle the seed widget's `control_after_generate` to `randomize` for a fresh combo every queue.

## Chaining example

```
[Camera] ──prompt──▶ [Expression] ──prompt──▶ [Pose] ──prompt──▶ [CLIPTextEncode]
```

With all defaults the final string is:

```
Change camera angle to front view eye-level shot medium shot, Change facial expression to neutral, Change pose to standing
```

Disconnect any `previous_prompt` and that node becomes the new chain head — no leading separator.

## Option lists

- **Directions (8):** front, front-right quarter, right side, back-right quarter, back, back-left quarter, left side, front-left quarter
- **Vertical angles (4):** low-angle, eye-level, elevated, high-angle
- **Shot sizes (3):** close-up, medium shot, wide shot
- **Expressions (16):** neutral, smile, big smile, laughing, smirk, frown, sad, crying, angry, surprised, shocked, scared, disgusted, confused, winking, pouting
- **Poses (16):** standing, sitting, kneeling, crouching, lying down, walking, running, jumping, arms crossed, hands on hips, arms raised, leaning forward, leaning back, looking over shoulder, T-pose, contrapposto
- **Lighting (16):** soft natural light, harsh sunlight, golden hour, blue hour, overcast daylight, studio lighting, rim lighting, backlight, side lighting, top-down lighting, low-key lighting, high-key lighting, neon lighting, candlelight, moonlight, dramatic chiaroscuro
- **Camera types (39):** Kodak Brownie, pinhole, Bolex 16mm, Super 8, VHS camcorder, Sony Mavica, Sony Handycam, Polaroid SX-70, Polaroid 600, disposable film, Canon AE-1, Nikon F3, Pentax K1000, Olympus OM-1, Leica M6, Lomography LC-A, Holga, Hasselblad 500C/M, large format view, Canon EOS 5D Mark IV, Nikon D850, Sony Alpha A7 III, Fujifilm X100V, Leica Q2, Hasselblad X1D, iPhone 15 Pro, Samsung Galaxy, GoPro Hero, DJI Mavic, Arri Alexa, RED Komodo, Panavision Panaflex, IMAX 70mm, anamorphic lens, CCTV, webcam, dashcam, thermal, night vision
