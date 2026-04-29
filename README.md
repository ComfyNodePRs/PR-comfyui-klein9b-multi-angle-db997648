# comfyui-klein9b-multi-angle

ComfyUI custom-node pack with three chainable prompt selectors:

- **Camera Angle Selector** — `Change camera angle to {direction} {vertical_angle} shot {shot_size}`
- **Facial Expression Selector** — `Change facial expression to {expression}`
- **Pose Selector** — `Change pose to {pose}`

Each node outputs a single `prompt` (STRING) and accepts an optional upstream `previous_prompt`, so you can daisy-chain them.

## Install

Copy or symlink this folder into `ComfyUI/custom_nodes/`:

```
ComfyUI/custom_nodes/comfyui-klein9b-multi-angle/
```

Restart ComfyUI. Camera node lives under `prompt/camera`; expression and pose under `prompt/character`.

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
