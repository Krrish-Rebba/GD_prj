using System.Collections.Generic;
using UnityEngine;
using UnityEngine.SceneManagement;

namespace EchoesOfAsterion
{
    public class GameBootstrap : MonoBehaviour
    {
        public static GameBootstrap Instance { get; private set; }
        public bool PowerRestored { get; private set; }
        public bool PlayerIsLit => flashlight && flashlight.enabled;
        PlayerZeroG player;
        Light flashlight;
        readonly List<InteractableTask> tasks = new List<InteractableTask>();
        string hudText;
        int level;
        string eventText = "";
        float eventEnds;
        float empEnds;
        int decoysRemaining;
        AlienAI child;
        bool finaleActive;
        bool escaped;
        AudioDirector audioDirector;

        public bool IsEmpActive => Time.time < empEnds;
        public bool FatherDistracted { get; private set; }

        void Awake()
        {
            Instance = this;
            QualitySettings.shadowDistance = 18f;
            QualitySettings.pixelLightCount = 2;
            Application.targetFrameRate = 60;
            CampaignSession.Load();
            audioDirector = gameObject.AddComponent<AudioDirector>();
            BuildLevel(Mathf.Clamp(CampaignSession.CurrentLevel, 0, Campaign.Levels.Length - 1));
        }
        void Update()
        {
            if (Input.GetKeyDown(KeyCode.F) && flashlight && !IsEmpActive) flashlight.enabled = !flashlight.enabled;
            if (Input.GetKeyDown(KeyCode.E)) TryInteract();
            if (Input.GetKeyDown(KeyCode.Q)) DeployDecoy();
            if (audioDirector && player) audioDirector.SetThrusters(player.MovementIntensity);
            DrawHud();
        }
        void BuildLevel(int index)
        {
            level = index; var d = Campaign.Levels[level];
            RenderSettings.ambientLight = new Color(.008f, .012f, .018f);
            decoysRemaining = 2;
            CreatePlayer(); CreateHull(d.corridorLength); CreateTasks(d); CreateAliens(d);
            ShowEvent(d.briefing);
        }
        void CreatePlayer()
        {
            var p = new GameObject("Player"); p.transform.position = new Vector3(0, 0, -12);
            p.AddComponent<CharacterController>().radius = .35f; p.GetComponent<CharacterController>().height = 1.6f;
            player = p.AddComponent<PlayerZeroG>();
            var cam = new GameObject("View"); cam.transform.SetParent(p.transform); cam.transform.localPosition = Vector3.zero; cam.AddComponent<Camera>(); cam.GetComponent<Camera>().nearClipPlane = .03f; player.viewCamera = cam.GetComponent<Camera>();
            flashlight = cam.AddComponent<Light>(); flashlight.type = LightType.Spot; flashlight.range = 13; flashlight.spotAngle = 58; flashlight.intensity = 2.2f; flashlight.color = new Color(.62f, .8f, 1f);
        }
        void CreateHull(float length)
        {
            CreateBox("Floor", new Vector3(0, -2.3f, length / 2 - 10), new Vector3(9, .25f, length), new Color(.05f,.07f,.09f));
            CreateBox("Ceiling", new Vector3(0, 2.3f, length / 2 - 10), new Vector3(9, .25f, length), new Color(.04f,.05f,.07f));
            CreateBox("Left Hull", new Vector3(-4.5f, 0, length / 2 - 10), new Vector3(.25f, 5, length), new Color(.05f,.06f,.08f));
            CreateBox("Right Hull", new Vector3(4.5f, 0, length / 2 - 10), new Vector3(.25f, 5, length), new Color(.05f,.06f,.08f));
            for (int z = -7; z < length - 10; z += 8) { var l = new GameObject("Emergency strip").AddComponent<Light>(); l.type = LightType.Point; l.range = 3; l.intensity = .45f; l.color = new Color(.7f,.06f,.03f); l.transform.position = new Vector3(0, 2f, z); }
        }
        void CreateTasks(LevelDefinition d)
        {
            tasks.Clear(); MakeTask(d.taskA, new Vector3(-2.2f, 0, d.corridorLength*.35f-10)); MakeTask(d.taskB, new Vector3(2.2f, 0, d.corridorLength*.72f-10));
        }
        void MakeTask(string title, Vector3 position)
        {
            var g = GameObject.CreatePrimitive(PrimitiveType.Cube); g.name = title; g.transform.position = position; g.transform.localScale = new Vector3(1.1f, 1.1f, .4f);
            g.GetComponent<Renderer>().material.color = new Color(.14f,.35f,.45f); var t = g.AddComponent<InteractableTask>(); t.prompt = title; t.indicator = g.GetComponent<Renderer>(); tasks.Add(t);
        }
        void CreateAliens(LevelDefinition d)
        {
            var baby = GameObject.CreatePrimitive(PrimitiveType.Sphere); baby.name = "The Child"; baby.transform.position = new Vector3(1, 0, 4); baby.transform.localScale = Vector3.one*.65f; baby.GetComponent<Renderer>().material.color = new Color(.14f,.6f,.48f); var b = baby.AddComponent<AlienAI>(); b.kind=AlienAI.Kind.Baby; b.player=player.transform; b.speed=1.1f+d.threat*.08f; child = b;
            if (d.threat >= 3)
            {
                var father=GameObject.CreatePrimitive(PrimitiveType.Capsule); father.name="The Father"; father.transform.position=new Vector3(0,0,d.corridorLength-12); father.transform.localScale=new Vector3(1.4f,1.4f,1.4f); father.GetComponent<Renderer>().material.color=new Color(.08f,.1f,.08f);
                var f=father.AddComponent<AlienAI>(); f.kind=AlienAI.Kind.Father; f.player=player.transform; f.speed=1.2f+d.threat*.18f; f.noticeDistance=7+d.threat*.65f;
                f.patrolCenter = father.transform.position; f.patrolDistance = Mathf.Max(8f, d.corridorLength * .24f);
            }
        }
        void TryInteract()
        {
            if (Physics.Raycast(player.viewCamera.transform.position, player.viewCamera.transform.forward, out RaycastHit hit, 3f))
            {
                var task=hit.collider.GetComponent<InteractableTask>();
                if(task && !task.complete) { task.Interact(); return; }
                var pod = hit.collider.GetComponent<EscapePod>();
                if (pod) { pod.Interact(); return; }
            }

            if (finaleActive && child && Vector3.Distance(player.transform.position, child.transform.position) < 2f) HandoverChild();
        }
        public void CompleteTask(InteractableTask task) { audioDirector.PlayTerminal(); ShowEvent(task.prompt + " complete."); if (tasks.TrueForAll(x=>x.complete)) Invoke(nameof(Advance), 1.5f); }
        void Advance()
        {
            if (level == Campaign.Levels.Length-1)
            {
                StartFinale();
                return;
            }

            CampaignSession.AdvanceSector();
            SceneManager.LoadScene(SceneManager.GetActiveScene().buildIndex);
        }
        public void RestartLevel(string reason)
        {
            if (IsInvoking(nameof(Reload))) return;
            bool campaignReset = CampaignSession.ConsumeRecovery();
            string status = campaignReset
                ? "The Asterion goes silent. The campaign has restarted."
                : reason + " Recovery used: " + CampaignSession.RecoveriesRemaining + " remaining.";
            audioDirector.PlayAlarm();
            ShowEvent(status);
            Invoke(nameof(Reload), 2f);
        }
        public void TriggerEmp(float seconds)
        {
            if (IsEmpActive) return;
            empEnds = Time.time + seconds;
            if (flashlight) flashlight.enabled = false;
            audioDirector.PlayEmp();
            ShowEvent("EMP surge. Suit systems are offline.");
        }
        void DeployDecoy()
        {
            if (decoysRemaining <= 0)
            {
                ShowEvent("No light decoys remaining in this sector.");
                return;
            }

            Vector3 position = player.viewCamera.transform.position + player.viewCamera.transform.forward * 7f;
            if (Physics.Raycast(player.viewCamera.transform.position, player.viewCamera.transform.forward, out RaycastHit hit, 12f)) position = hit.point - hit.normal * .2f;
            var beacon = GameObject.CreatePrimitive(PrimitiveType.Sphere);
            beacon.name = "Emergency light decoy";
            beacon.transform.position = position;
            beacon.transform.localScale = Vector3.one * .22f;
            beacon.GetComponent<Renderer>().material.color = new Color(1f, .28f, .06f);
            var light = beacon.AddComponent<Light>();
            light.type = LightType.Point; light.color = new Color(1f, .12f, .02f); light.intensity = 3f; light.range = 8f;
            beacon.AddComponent<DecoyBeacon>();
            decoysRemaining--;
            audioDirector.PlayDecoy();
            ShowEvent("Emergency light decoy deployed.");
        }
        void StartFinale()
        {
            if (finaleActive) return;
            finaleActive = true;
            PowerRestored = true;
            var d = Campaign.Levels[level];
            var pod = GameObject.CreatePrimitive(PrimitiveType.Capsule);
            pod.name = "Secondary Escape Pod";
            pod.transform.position = new Vector3(0f, 0f, d.corridorLength - 14f);
            pod.transform.localScale = new Vector3(1.5f, 1.5f, 2.5f);
            pod.GetComponent<Renderer>().material.color = new Color(.18f, .48f, .65f);
            pod.AddComponent<EscapePod>();
            ShowEvent("Main power restored. The Father is coming. Stay close to the Child, then press [E] to hand it over.");
        }
        void HandoverChild()
        {
            if (FatherDistracted) return;
            FatherDistracted = true;
            child.gameObject.SetActive(false);
            ShowEvent("The Child answers your outstretched hand. The Father turns toward it. Reach the pod.");
        }
        public void EscapeAsterion()
        {
            if (escaped) return;
            escaped = true;
            audioDirector.PlayEscape();
            ShowEvent("ESCAPE SUCCESSFUL. The Asterion drifts into the dark behind you.");
        }
        void Reload() => SceneManager.LoadScene(SceneManager.GetActiveScene().buildIndex);
        public void ShowEvent(string message) { eventText=message; eventEnds=Time.time+5f; }
        void DrawHud()
        {
            var d=Campaign.Levels[level]; string a=tasks.Count>0 ? (tasks[0].complete?"✓ ":"□ ")+d.taskA : ""; string b=tasks.Count>1 ? (tasks[1].complete?"✓ ":"□ ")+d.taskB : "";
            string recoveries = new string('◈', CampaignSession.RecoveriesRemaining) + new string('◇', CampaignSession.RecoveriesUsed);
            string finalePrompt = finaleActive && !FatherDistracted ? "\n\nReach the Child and press [E] to hand it over." : "";
            hudText=$"ECHOES OF ASTERION\n{d.title}\nRecoveries: {recoveries}   Decoys: {decoysRemaining}\n\n{a}\n{b}\n\n[E] interact  [F] flashlight  [Q] decoy" + finalePrompt + (IsEmpActive ? "\n\nEMP INTERFERENCE" : "") + (player.IsNumb ? $"\n\nNEURAL NUMBNESS: {player.NumbRemaining:0}s" : "") + (Time.time<eventEnds ? "\n\n"+eventText : "");
        }
        void OnGUI()
        {
            if (string.IsNullOrEmpty(hudText)) return;
            var style = new GUIStyle(GUI.skin.label) { fontSize = 19, normal = { textColor = Color.white } };
            GUI.Label(new Rect(18, 18, 820, 240), hudText, style);
        }
        GameObject CreateBox(string name, Vector3 pos, Vector3 scale, Color color) { var g=GameObject.CreatePrimitive(PrimitiveType.Cube); g.name=name; g.transform.position=pos; g.transform.localScale=scale; g.GetComponent<Renderer>().material.color=color; return g; }
    }
}
