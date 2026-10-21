namespace EchoesOfAsterion
{
    // Static state intentionally survives scene reloads while the game is running.
    public static class CampaignSession
    {
        public const int MaxRecoveries = 3;
        const string LevelKey = "Asterion.CurrentLevel";
        const string RecoveriesKey = "Asterion.RecoveriesUsed";
        static bool loaded;

        public static int CurrentLevel { get; private set; }
        public static int RecoveriesUsed { get; private set; }
        public static int RecoveriesRemaining => MaxRecoveries - RecoveriesUsed;

        public static void Load()
        {
            if (loaded) return;
            CurrentLevel = UnityEngine.Mathf.Max(0, UnityEngine.PlayerPrefs.GetInt(LevelKey, 0));
            RecoveriesUsed = UnityEngine.Mathf.Clamp(UnityEngine.PlayerPrefs.GetInt(RecoveriesKey, 0), 0, MaxRecoveries);
            loaded = true;
        }

        public static void AdvanceSector()
        {
            CurrentLevel++;
            Save();
        }

        // Returns true when the fourth death resets the campaign.
        public static bool ConsumeRecovery()
        {
            if (RecoveriesUsed >= MaxRecoveries)
            {
                ResetCampaign();
                return true;
            }

            RecoveriesUsed++;
            Save();
            return false;
        }

        public static void ResetCampaign()
        {
            CurrentLevel = 0;
            RecoveriesUsed = 0;
            Save();
        }

        static void Save()
        {
            UnityEngine.PlayerPrefs.SetInt(LevelKey, CurrentLevel);
            UnityEngine.PlayerPrefs.SetInt(RecoveriesKey, RecoveriesUsed);
            UnityEngine.PlayerPrefs.Save();
        }
    }
}
