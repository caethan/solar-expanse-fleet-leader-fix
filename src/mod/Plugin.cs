#nullable disable
using BepInEx;
using BepInEx.Logging;
using HarmonyLib;

namespace SolarExpanseFleetLeaderFix
{
    [BepInPlugin(PluginGuid, "Fleet Leader Fix", "1.0.0")]
    public class Plugin : BaseUnityPlugin
    {
        internal const string PluginGuid = "com.mod.solarexpanse.fleetleaderfix";

        internal static ManualLogSource Log;

        void Awake()
        {
            Log = base.Logger;
            new Harmony(PluginGuid).PatchAll();
            Log.LogInfo("Fleet Leader Fix loaded");
        }
    }
}
