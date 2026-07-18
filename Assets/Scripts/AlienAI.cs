using UnityEngine;

namespace EchoesOfAsterion
{
    public class AlienAI : MonoBehaviour
    {
        public enum Kind { Baby, Father }
        public Kind kind;
        public Transform player;
        public float speed = 2f;
        public float noticeDistance = 11f;
        float nextJump;
        Renderer body;

        void Start() { body = GetComponent<Renderer>(); }
        void Update()
        {
            if (!player || GameBootstrap.Instance.PowerRestored && kind == Kind.Father) return;
            float distance = Vector3.Distance(transform.position, player.position);
            bool playerLit = GameBootstrap.Instance.PlayerIsLit;
            if (kind == Kind.Baby)
            {
                // The child is inquisitive: it shadows, startles, and disables but never kills.
                Vector3 orbit = player.position + Quaternion.Euler(0, Time.time * 38f, 0) * Vector3.forward * 2.4f;
                transform.position = Vector3.MoveTowards(transform.position, orbit, speed * Time.deltaTime);
                if (distance < 1.35f && Time.time > nextJump) { player.GetComponent<PlayerZeroG>().Numb(45f); nextJump = Time.time + 55f; GameBootstrap.Instance.ShowEvent("The child touches your suit. Your limbs go numb."); }
            }
            else if (distance < noticeDistance && playerLit)
            {
                transform.position = Vector3.MoveTowards(transform.position, player.position, speed * Time.deltaTime);
                if (distance < 1.45f) GameBootstrap.Instance.RestartLevel("The father found you.");
            }
        }
    }
}
