# Orin made truly headless — 2026-12-27 (Casey direction 16:10 AKST)

Casey: the Orin's TV never showed a picture at any mode (4K30 / 1080p60 / 720p60, all verified scanning out), and the box is used headless anyway — so remove the desktop overhead entirely.

## What was done (live, no reboot)

- `systemctl set-default multi-user.target` (was graphical.target)
- `systemctl disable --now gdm.service` — display-manager.service symlink removed; greeter stack (gnome-shell, mutter, Xwayland, gsd-*) gone
- `systemctl disable --now orin-novnc orin-x11vnc` — **disabled, not deleted**; they only existed to serve the desktop
- The greeter `monitors.xml` (720p pin) left in place — harmless, and correct if the GUI ever returns

## Before / after (same boot, measured minutes apart)

- RAM used: 2.6 GiB → 2.3 GiB; available: 4.7 GiB → 5.0 GiB (~300 MB net freed; greeter RSS was ~570 MB incl. shared pages)
- Load unchanged; llama-server (SmolLM2-360M, :8001) never restarted — same PID, `/health` ok after

## Re-verified after the change

- SSH lands both routes (LAN + Oracle tunnel slot 2224, tunnel service active)
- nvgpu present (igpu0, active)
- Uno Q #1 still adb-online (`device`)
- llama.cpp workload unaffected

## Re-enable path (one command set, if a desktop is ever wanted again)

```
sudo systemctl set-default graphical.target
sudo systemctl enable --now gdm.service
sudo systemctl enable --now orin-novnc orin-x11vnc   # only if remote desktop is wanted too
```
