using UnityEngine;

namespace EchoesOfAsterion
{
    public class InteractableTask : MonoBehaviour
    {
        public string prompt = "Interact";
        public bool complete;
        public Renderer indicator;
        public void Interact()
        {
            if (complete) return;
            complete = true;
            if (indicator) indicator.material.color = new Color(.12f, .85f, .5f);
            GameBootstrap.Instance.CompleteTask(this);
        }
    }
}
