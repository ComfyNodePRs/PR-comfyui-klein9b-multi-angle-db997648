# comfyui-klein9b-multi-angle

ComfyUI custom node: **Camera Angle Selector**.

Pick a camera angle from three dropdowns (direction, vertical angle, shot size) and get a single prompt string of the form:

```
Change camera angle to {direction} {vertical_angle} shot {shot_size}
```

Covers the full 96-combination matrix (3 shot sizes × 4 vertical angles × 8 directions).

## Install

Clone (or copy) this folder into `ComfyUI/custom_nodes/`:

```
ComfyUI/custom_nodes/comfyui-klein9b-multi-angle/
```

Restart ComfyUI. The node appears under `prompt/camera → Camera Angle Selector`.

## Inputs

| Input | Default | Notes |
|---|---|---|
| `direction` | `front view` | 8 options + `random` |
| `vertical_angle` | `eye-level` | `low-angle`, `eye-level`, `elevated`, `high-angle` + `random` |
| `shot_size` | `medium shot` | `close-up`, `medium shot`, `wide shot` + `random` |
| `prefix` | `Change camera angle to ` | configurable |
| `seed` | `0` | seeds the RNG when any dropdown is set to `random` |

**Output:** `prompt` (STRING).

## Random mode

Set any dropdown to `random` and the value is sampled from that dropdown's choices using `random.Random(seed)`. Same seed → same output. Toggle `control_after_generate` on the seed widget to `randomize` for a fresh combo on every queue.

## Example

Defaults produce:

```
Change camera angle to front view eye-level shot medium shot
```
