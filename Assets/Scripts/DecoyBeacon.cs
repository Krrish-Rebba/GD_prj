using System.Collections.Generic;
using UnityEngine;

namespace EchoesOfAsterion
{
    public class DecoyBeacon : MonoBehaviour
    {
        public static readonly List<DecoyBeacon> Active = new List<DecoyBeacon>();
        public float lifetime = 8f;

        void OnEnable() => Active.Add(this);
        void OnDisable() => Active.Remove(this);
        void Update()
        {
            lifetime -= Time.deltaTime;
            if (lifetime <= 0f) Destroy(gameObject);
        }
    }
}
