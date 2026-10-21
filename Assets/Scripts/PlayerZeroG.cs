using UnityEngine;

namespace EchoesOfAsterion
{
    [RequireComponent(typeof(CharacterController))]
    public class PlayerZeroG : MonoBehaviour
    {
        public float thrust = 5f;
        public float brake = 7f;
        public float lookSensitivity = 1.8f;
        public Camera viewCamera;
        CharacterController controller;
        Vector3 velocity;
        float pitch;
        float numbUntil;

        void Awake()
        {
            controller = GetComponent<CharacterController>();
            if (!viewCamera) viewCamera = GetComponentInChildren<Camera>();
            Cursor.lockState = CursorLockMode.Locked;
        }

        void Update()
        {
            pitch = Mathf.Clamp(pitch - Input.GetAxis("Mouse Y") * lookSensitivity, -80f, 80f);
            transform.Rotate(0f, Input.GetAxis("Mouse X") * lookSensitivity, 0f);
            viewCamera.transform.localRotation = Quaternion.Euler(pitch, 0f, 0f);
            if (Time.time < numbUntil) { velocity = Vector3.Lerp(velocity, Vector3.zero, brake * Time.deltaTime); controller.Move(velocity * Time.deltaTime); return; }
            Vector3 input = new Vector3(Input.GetAxisRaw("Horizontal"), Input.GetKey(KeyCode.Space) ? 1 : Input.GetKey(KeyCode.LeftControl) ? -1 : 0, Input.GetAxisRaw("Vertical"));
            Vector3 desired = transform.TransformDirection(input.normalized) * thrust;
            velocity = Vector3.MoveTowards(velocity, desired, thrust * 2f * Time.deltaTime);
            if (input.sqrMagnitude < .01f) velocity = Vector3.Lerp(velocity, Vector3.zero, brake * Time.deltaTime);
            controller.Move(velocity * Time.deltaTime);
        }

        public void Numb(float seconds) => numbUntil = Mathf.Max(numbUntil, Time.time + seconds);
        public bool IsNumb => Time.time < numbUntil;
        public float NumbRemaining => Mathf.Max(0, numbUntil - Time.time);
        public float MovementIntensity => Mathf.Clamp01(velocity.magnitude / thrust);
    }
}
