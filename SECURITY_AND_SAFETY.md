# Security and safety considerations

- Face recognition is not equivalent to identity proof and is vulnerable to
  presentation attacks (printed photos, screens, masks) unless liveness controls
  are independently designed and validated.
- Use a second factor for real access control.
- Obtain explicit consent before enrolling face images.
- Keep biometric data local, access-controlled, encrypted at rest where feasible,
  and retained only as long as necessary.
- Never commit face images, labels, trained biometric models, passwords, or logs
  to a public repository.
- Change the Flask secret and dashboard credentials before use.
- Do not expose the development Flask server to the internet.
- Ensure a manual mechanical exit and fire-safe lock behavior.
- Test the relay output without the lock connected before enabling hardware.
- The supplied model and relay configuration are examples, not certified security.
