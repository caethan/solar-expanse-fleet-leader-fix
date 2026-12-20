#nullable disable
using System;
using CustomUpdate;
using HarmonyLib;

namespace SolarExpanseFleetLeaderFix.Patches
{
    /// <summary>
    /// A spacecraft in Launch, Fly or Landing must have its component enabled, because
    /// Spacecraft.FixedUpdate is the only thing that moves it through those phases
    /// (Launch -> Fly after a day, Fly -> Landing when the trajectory finishes, Landing -> None).
    ///
    /// Vanilla breaks this for ships that were once a fleet follower. SetMultiMission disables the
    /// component of every follower past the visible formation slots (index > 1) as a cheap way to
    /// park it. When the fleet lands, SetCurrentlyOnThisObjectSendingMultiAndClearmultiMission
    /// releases the followers by clearing multiMissionParent directly, so nothing turns the
    /// component back on. If that ship later leads its own mission, Launch() puts it in the Launch
    /// phase but FixedUpdate never ticks: the mission sits "in transit" past 100% forever, and a
    /// reload just marks it complete (cargo delivered, ships left at the origin).
    ///
    /// ChangeStage is called for every phase transition, including the one Launch() makes, so
    /// enforcing the rule here covers every way a ship can start flying. Parked followers stay in
    /// phase None and keep vanilla's optimisation.
    /// </summary>
    [HarmonyPatch(typeof(Spacecraft), "ChangeStage")]
    internal static class SpacecraftChangeStagePatch
    {
        static void Postfix(Spacecraft __instance)
        {
            try
            {
                if (__instance == null || __instance.enabled) return;
                if (!NeedsFixedUpdate(__instance.CurrentPhase)) return;

                __instance.enabled = true;
                Plugin.Log.LogInfo(
                    $"Re-enabled spacecraft {__instance.ID} '{__instance.GetSpacecraftName()}' entering " +
                    $"{__instance.CurrentPhase}; it had been left disabled from an earlier fleet.");
            }
            catch (Exception ex)
            {
                Plugin.Log.LogError($"Fleet leader check threw: {ex}");
            }
        }

        static bool NeedsFixedUpdate(Spacecraft.EPhase phase) =>
            phase == Spacecraft.EPhase.Launch ||
            phase == Spacecraft.EPhase.Fly ||
            phase == Spacecraft.EPhase.Landing;
    }
}
