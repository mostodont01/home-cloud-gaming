# Setup log

## 2026-12-18: first install

- **Desktop:** `winget install --id LizardByte.Sunshine -e --silent` (Sunshine 2026.914.233613). Runs as `SunshineService`.
  Web UI: https://192.168.1.87:47990 (LAN only; self-signed certificate warning is normal).
- **Laptop:** `flatpak install --user flathub com.moonlight_stream.Moonlight` → run `flatpak run com.moonlight_stream.Moonlight`.
- Both on home Wi-Fi: desktop 192.168.1.87, laptop 192.168.1.58 (DHCP, may change).

### Encoder probe (from `C:\Program Files\Sunshine\config\sunshine.log`)
- `nvenc`: **fails**: `NvEncInitializeEncoder() failed: NV_ENC_ERR_INVALID_PARAM`. Quadro K4000 = Kepler, first-gen NVENC, driver 475.14 (last Kepler branch); Sunshine needs Pascal+.
- `quicksync`, `amdvce`, `mediafoundation`: not supported.
- **Using `libx264` (software, CPU).** The i7-4770S has to encode *and* run the game → start at 720p60, ~10 Mbps.
- No ViGEmBus → no gamepad yet (keyboard + mouse work).

`host/check.ps1` prints service state, IPs and the encoder lines of the log:
`scp host/check.ps1 desktop:check-hcg.ps1 && ssh desktop powershell -ExecutionPolicy Bypass -File check-hcg.ps1`

## Ideas to try
- Stream only the game, not the whole desktop: Sunshine "Applications" can start a game directly; a virtual display (e.g. Apollo fork / virtual display driver) could keep the PC's real screen free.
- Old NVENC path: an older Sunshine build or own streamer using Video Codec SDK ≤ 11 might still drive Kepler NVENC.
- Ethernet cable for the desktop instead of Wi-Fi.

## 2026-12-18: one app per game
- `host/games.json` lists the Steam games on the desktop; `python3 host/make_apps.py > apps.json` turns them into Sunshine apps (`steam://rungameid/<id>`).
- Epic games use `epic_id` (`namespace:item:app`, copied from the desktop shortcut Epic creates) and a `cover` file name.
- Installed to `C:\Program Files\Sunshine\config\apps.json` (original kept as `apps.json.bak`), then `net stop/start SunshineService`.
- Moonlight preset (laptop, flatpak config): 1280×720, 60 FPS, 10 Mbps, H.264, V-Sync off.

## Web UI from the laptop: CSRF error
Opening the web UI at the LAN address gives "CSRF Protection Error". Fix: `host/sunshine.conf` →
`C:\Program Files\Sunshine\config\sunshine.conf` with `csrf_allowed_origins = https://192.168.1.87:47990`
(no trailing space: cmd `echo ... &&` adds one, so write it with PowerShell `Set-Content`), then restart the service.

## Mouse and keyboard dead in the stream: the PC's `off` command
Picture fine, pointer stuck or flickering, no clicks. Sunshine received the input (visible with `min_log_level = debug`),
but `off -p ...` (own script in `~\bin` on the desktop: screens off + input lock) was still running and its low-level hooks swallowed everything.
- Fixed 2026-12-18 in `off.cs`: events marked as injected (`LLKHF_INJECTED` / `LLMHF_INJECTED`) pass through; only the PC's own keyboard and mouse are blocked, wake or unlock.
- The screens may stay on until 5 minutes after the last remote input.
- Any program on the PC that simulates input gets through too. Old version: `off.cs.bak`, `off.ps1.bak`.
- If it happens again: check for another program with a mouse hook.
