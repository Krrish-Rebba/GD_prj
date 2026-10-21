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
        public Vector3 patrolCenter;
        public float patrolDistance = 10f;
        float nextJump;
        float nextEmp;
        Renderer body;

        void Start() { body = GetComponent<Renderer>(); }
        void Update()
        {
            if (!player || GameBootstrap.Instance.FatherDistracted && kind == Kind.Father) return;
            float distance = Vector3.Distance(transform.position, player.position);
            bool playerLit = GameBootstrap.Instance.PlayerIsLit;
            if (kind == Kind.Baby)
            {
                // The child is inquisitive: it shadows, startles, and disables but never kills.
                Vector3 orbit = player.position + Quaternion.Euler(0, Time.time * 38f, 0) * Vector3.forward * 2.4f;
                transform.position = Vector3.MoveTowards(transform.position, orbit, speed * Time.deltaTime);
                if (distance < 1.35f && Time.time > nextJump) { player.GetComponent<PlayerZeroG>().Numb(45f); nextJump = Time.time + 55f; GameBootstrap.Instance.ShowEvent("The child touches your suit. Your limbs go numb."); }
            }
            else
            {
                Transform decoyTarget = null;
                float decoyDistance = float.MaxValue;
                foreach (var decoy in DecoyBeacon.Active)
                {
                    if (!decoy) continue;
                    float candidateDistance = Vector3.Distance(transform.position, decoy.transform.position);
                    if (candidateDistance < decoyDistance)
                    {
                        decoyTarget = decoy.transform;
                        decoyDistance = candidateDistance;
                    }
                }

                bool chasing = distance < noticeDistance && playerLit || decoyTarget != null;
                if (chasing)
                {
                    Transform target = decoyTarget ? decoyTarget : player;

                    transform.position = Vector3.MoveTowards(transform.position, target.position, speed * Time.deltaTime);
                    if (distance < noticeDistance * .72f && Time.time >= nextEmp)
                    {
                        nextEmp = Time.time + 14f;
                        GameBootstrap.Instance.TriggerEmp(5f);
                    }
                    if (target == player && distance < 1.45f) GameBootstrap.Instance.RestartLevel("The father found you.");
                }
                else
                {
                    Vector3 patrolTarget = patrolCenter + Vector3.forward * Mathf.Sin(Time.time * .35f) * patrolDistance;
                    transform.position = Vector3.MoveTowards(transform.position, patrolTarget, speed * .45f * Time.deltaTime);
                }
            }
        }
    }
}
