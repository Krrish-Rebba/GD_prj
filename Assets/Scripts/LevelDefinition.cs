using System;
using UnityEngine;

namespace EchoesOfAsterion
{
    [Serializable]
    public class LevelDefinition
    {
        public string title;
        [TextArea] public string briefing;
        public string taskA;
        public string taskB;
        [Range(0, 10)] public int threat;
        public float corridorLength;

        public LevelDefinition(string title, string briefing, string taskA, string taskB, int threat, float corridorLength)
        {
            this.title = title; this.briefing = briefing; this.taskA = taskA; this.taskB = taskB;
            this.threat = threat; this.corridorLength = corridorLength;
        }
    }

    public static class Campaign
    {
        public static readonly LevelDefinition[] Levels =
        {
            new LevelDefinition("01 · Sample Lab", "The rock split. Keep your light off when you can.", "Retrieve the specimen log", "Purge the broken incubator", 1, 34),
            new LevelDefinition("02 · Cryo Annex", "Follow the service duct toward the crew spine.", "Thaw the door coolant", "Find the missing access key", 2, 38),
            new LevelDefinition("03 · Medical Bay", "Something small is taking useful things.", "Scan the survivor tags", "Restart the med-bay relay", 3, 42),
            new LevelDefinition("04 · Habitation Ring", "The father is somewhere beyond the walls.", "Recover the captain's card", "Seal the open berth", 4, 46),
            new LevelDefinition("05 · Hydroponics", "Use the dark. It cannot see where no light reaches.", "Drain the mist system", "Restore the path beacon", 5, 50),
            new LevelDefinition("06 · Cargo Truss", "The baby keeps watching. It is learning you.", "Release the cargo clamp", "Locate the flight recorder", 6, 54),
            new LevelDefinition("07 · Engineering", "The shuttle still has enough power for one escape.", "Prime the auxiliary reactor", "Route power to command", 7, 58),
            new LevelDefinition("08 · Navigation", "The large shape is no longer roaming at random.", "Calibrate the star tracker", "Download the escape vector", 8, 62),
            new LevelDefinition("09 · Command Approach", "The command center is close. Do not let it see you.", "Unlock the command iris", "Transmit the distress ping", 9, 66),
            new LevelDefinition("10 · Command Center", "Power returns. The pod is waiting behind the final hatch.", "Restore main power", "Arm the escape pod", 10, 72)
        };
    }
}
