using UnityEngine;

namespace EchoesOfAsterion
{
    public class EscapePod : MonoBehaviour
    {
        public void Interact()
        {
            if (!GameBootstrap.Instance.FatherDistracted)
            {
                GameBootstrap.Instance.ShowEvent("The pod is locked. The child is still between you and the Father.");
                return;
            }

            GameBootstrap.Instance.EscapeAsterion();
        }
    }
}
