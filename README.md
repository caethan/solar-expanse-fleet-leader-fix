# Solar Expanse Fleet Leader Fix

A BepInEx 5 plugin that fixes missions stuck "in transit" past 100% when their lead ship was once
a follower in a large fleet.

## The bug

`Spacecraft.FixedUpdate` is what moves a ship through its flight: Launch → Fly after a day,
Fly → Landing when the trajectory's lerp reaches 1, Landing → None.

When a fleet is planned (`PMMissionParameter.DoStuffToSCLVSendingMultiPart1`), every follower goes
through `Spacecraft.SetMultiMission`. Followers past the visible formation slots (index > 1) get
`enabled = false` as a cheap way to park them. When the fleet lands,
`SetCurrentlyOnThisObjectSendingMultiAndClearmultiMission` releases the followers by clearing
`multiMissionParent` directly, and nothing turns the component back on.

If one of those ships later **leads** a mission, `Launch()` sets the phase to Launch, but its
`FixedUpdate` never runs. The mission tooltip counts past 100% forever. Saving and reloading makes
`Company.LoadMissionOne` mark the overdue mission complete, which delivers the cargo but leaves the
ships at the origin.

Sails show it most because they are the ships typically sent in fleets of dozens.

Diagnosed on 0.26.12.2.15 BETA: both stuck missions had a lead sail in `phase=Launch`, `enabled=False`.

## The fix

A postfix on `Spacecraft.ChangeStage` enforces one rule: a ship in Launch, Fly or Landing has its
component enabled. `Launch()` goes through `ChangeStage`, so every flight start is covered. Parked
followers stay in phase None and keep vanilla's optimisation.

Missions that are already stuck are not rescued in place. Reloading completes them (the vanilla
behaviour above); from then on, new launches fly normally.

## Build

```powershell
./build.ps1
```

Installs into `BepInEx/plugins/SolarExpanseFleetLeaderFix/`.

## Steam Workshop

The game's built-in mod tool (Mods menu) uploads the whole `BepInEx/plugins/SolarExpanseFleetLeaderFix/`
folder, so the build installs there and that folder holds only the DLL and the preview image.

- **Title** comes from the `BepInPlugin` name ("Fleet Leader Fix") and is set only on the first upload.
- **Preview** is `workshop/SolarExpanseFleetLeaderFix.png`. The uploader finds it by the DLL's base name,
  and it must stay under 1 MB. Regenerate it with `python workshop/make_preview.py`.
- **Description** is set to just `Version: x.y.z` by the uploader. Paste `workshop/description.bbcode`
  into the Workshop page afterwards.
