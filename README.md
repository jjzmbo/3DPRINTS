# Turtle with Collar (Blender + 3D Print)

I made you a parametric Blender script that creates a **single-piece turtle with a collar** you can export as STL and print on your **Bambu Lab P1S**.

## Files
- `turtle_with_collar_blender.py` — run this in Blender to generate the model.

## Generate the model

### Option A: Blender UI
1. Open Blender.
2. Go to **Scripting**.
3. Open `turtle_with_collar_blender.py`.
4. Press **Run Script**.
5. Select `TurtleWithCollar` in the Outliner.
6. Export: **File → Export → STL** (Selection Only).

### Option B: Command line
```bash
blender --background --python turtle_with_collar_blender.py
```

## Print setup for Bambu P1S (starter profile)
- Material: **PLA**
- Layer height: **0.20 mm**
- Nozzle: **0.4 mm**
- Walls/perimeters: **3**
- Infill: **12–15% Gyroid**
- Supports: **On build plate only** (usually only under chin/collar overhang)
- Brim: **3–5 mm** (optional, helpful for first layer reliability)

## Suggested scaling
- Default script size is roughly palm-sized.
- Good first print scale: **100%**.
- For keychain-size turtle, try **50–65%** and use **0.12 mm** layer height.

## Customize the turtle shape
Edit the constants at the top of `turtle_with_collar_blender.py`, for example:
- Bigger shell: `SHELL_RADIUS_X`, `SHELL_RADIUS_Y`, `SHELL_RADIUS_Z`
- Thicker collar: `COLLAR_OUTER_RADIUS`, `COLLAR_THICKNESS`
- Chunkier legs: `LEG_RADIUS`, `LEG_LENGTH`

Then run the script again and re-export STL.
