# GPIO pin map

Example only; verify actual wiring and relay polarity before enabling output.

| Function | BCM GPIO |
|---|---:|
| Relay/lock-driver control | 17 |

The relay module may be active-low or active-high. Set `relay_active_high`
correctly in `config.yaml`. The code initializes the relay in its inactive
state. Test with the lock disconnected first, using a meter to verify output.

Do not connect lock coils directly to GPIO. Use a rated driver and appropriate
isolation/protection.
