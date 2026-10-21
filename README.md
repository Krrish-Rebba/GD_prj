# Echoes of Asterion

A low-poly, single-scene Unity horror prototype designed for older laptops. The player is in zero gravity, beginning in the sample laboratory and moving through ten escalating shuttle sectors to command and the escape pod.

## Open and play

1. Open this folder in **Unity Hub** using **Unity 6.5 (6000.5.4f1)**.
2. Open `Assets/Scenes/Main.unity` and press Play.
3. Use mouse to look, **WASD** to thrust, **Space/Ctrl** to move vertically, **F** for the suit light, **E** to operate a console, and **Q** to deploy an emergency light decoy.

## Gameplay rules

- Each sector has two blue objective consoles. Complete both to advance.
- The child alien follows and periodically numbs you for 45 seconds; it does not kill.
- From level 3 onward, the father patrols. It tracks your flashlight, can disable it with an EMP burst, and can be lured by light decoys. If it reaches you, a recovery is used; after three recoveries, the campaign restarts.
- After the final two tasks, main power returns and a secondary escape pod appears. Reach the Child, press **E** to hand it over and distract the Father, then interact with the pod.
- The prototype currently uses one procedural scene to keep memory use and draw calls low.

## Production next steps

Replace primitive meshes with modular shuttle pieces, add baked lightmaps and occlusion culling, then use ScriptableObjects for objective variants, audio cues, evidence pickups, and scripted jump-scares. The system deliberately contains no expensive post-processing, realtime GI, or high-poly models.
