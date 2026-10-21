using UnityEngine;

namespace EchoesOfAsterion
{
    public class AudioDirector : MonoBehaviour
    {
        AudioSource ambience;
        AudioSource thrusters;
        AudioSource cues;

        void Awake()
        {
            ambience = CreateSource("Hull ambience", true, BuildTone("Hull hum", 47f, 1f, .12f));
            thrusters = CreateSource("Thrusters", true, BuildTone("Thruster loop", 92f, .5f, .18f));
            cues = CreateSource("Suit cues", false, null);
            ambience.Play();
        }

        public void SetThrusters(float intensity)
        {
            thrusters.volume = Mathf.Lerp(thrusters.volume, intensity * .32f, Time.deltaTime * 8f);
            if (intensity > .03f && !thrusters.isPlaying) thrusters.Play();
        }

        public void PlayTerminal() => PlayCue(660f, .10f, .22f);
        public void PlayDecoy() => PlayCue(280f, .18f, .3f);
        public void PlayEmp() => PlayCue(76f, .42f, .42f);
        public void PlayAlarm() => PlayCue(155f, .30f, .38f);
        public void PlayEscape() => PlayCue(880f, .55f, .35f);

        AudioSource CreateSource(string sourceName, bool loop, AudioClip clip)
        {
            var source = new GameObject(sourceName).AddComponent<AudioSource>();
            source.transform.SetParent(transform);
            source.loop = loop;
            source.spatialBlend = 0f;
            source.playOnAwake = false;
            source.clip = clip;
            return source;
        }

        void PlayCue(float frequency, float duration, float volume)
        {
            cues.PlayOneShot(BuildTone("Suit cue", frequency, duration, volume));
        }

        static AudioClip BuildTone(string clipName, float frequency, float duration, float volume)
        {
            const int sampleRate = 22050;
            int samples = Mathf.CeilToInt(sampleRate * duration);
            var data = new float[samples];
            for (int i = 0; i < samples; i++)
            {
                float envelope = Mathf.Min(1f, i / (sampleRate * .02f), (samples - i) / (sampleRate * .04f));
                data[i] = Mathf.Sin(2f * Mathf.PI * frequency * i / sampleRate) * volume * envelope;
            }
            var clip = AudioClip.Create(clipName, samples, 1, sampleRate, false);
            clip.SetData(data, 0);
            return clip;
        }
    }
}
