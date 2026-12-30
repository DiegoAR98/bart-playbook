# Game animation: working rules

Put this in the game repo's `CLAUDE.md`. Background: [docs/game-animation.md](../docs/game-animation.md).

## First-person animations: design in Blender, prove in the game

When I ask for a hand, arm or weapon animation, do the work yourself in the live Blender (`<Blender MCP server>`), not by tuning numbers in the engine.

1. **Baseline.** Add a temporary Play Mode test under `<tests folder>` that equips the item and renders frames of rest, idle, walk, run, fire, aim and reload, with a log of the item, wrists and forearms per frame. Run it with `<headless test command>` and write down what looks wrong.
2. **Export.** A temporary Edit Mode test dumps the held item, the arm meshes and skin, the stored poses and the clips to one JSON file.
3. **Rig.** Build a rig in Blender from that file, and a simulator of the game's posing code. Before designing, check the simulator against the baseline log: wrists within `<2 mm>`.
4. **Design.** Hand first on the item's real geometry, then the arm, with no wrist twist. Render from the game camera (`<field of view>`) and look at every pose.
5. **Clips.** Generate them in code from key poses. They start and end on the held pose; a hand stays on the part it holds; a repeated action loops in place with a start and an end clip.
6. **Save the design** to `<design file>` as soon as it exists. Never keep it only in the Blender session.
7. **Apply** with a script that starts from the committed assets. Never hand-edit `<the engine's serialized files>`.
8. **Capture in the game after every change** and judge the frames as contact sheets. Right in Blender but wrong in the game is wrong.
9. **Tests.** Run `<the animation test suites>`. Tests that pin the old pose fail by design: report each one, say which are real limits the new pose exceeds, and never weaken one. Update tests only after I keep the new version.
10. **Wrap up.** Delete the temporary tests, save the Blender file under a new name in `<source art folder>`, send me the in-game pictures, and reopen the editor in Play on `<game scene>`.

## Never

- Never overwrite a Blender file I saved. Stop only the programs you started.
- Never say an animation looks good. Say what the captures show; whether it looks good is mine to say.
- Never recompile scripts while I am in Play Mode. Command-line runs need the editor closed.
- Never commit or push the result without my word.
