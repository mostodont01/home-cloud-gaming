# Home Cloud Gaming

My own "GeForce Now": games run on my desktop PC (Windows 11) and stream to my laptop (Linux), so I can play heavy games on the laptop.

## How it works

- **Host (desktop PC):** [Sunshine](https://github.com/LizardByte/Sunshine), the open-source game-stream server. It captures the screen, encodes video on the GPU and receives keyboard, mouse and controller input.
- **Client (laptop):** [Moonlight](https://moonlight-stream.org/), the open-source client. It decodes the stream (Intel Iris Plus, VA-API) and sends input back.
- **This repo:** setup notes, config, and my own glue around it: wake the desktop, one command to connect, a game list, and later play from outside the home over Tailscale.

## Hardware

- Host: i7-4770S, 32 GB RAM, NVIDIA Quadro K4000 (Kepler, first-generation NVENC: H.264 only), Realtek GbE, Intel AX210 Wi-Fi.
- Client: HP 14s-dq1xxx, i5-1035G1, Iris Plus G1 (decodes H.264/HEVC in hardware).

## Status

Sunshine + Moonlight installed (2026-12-18); NVENC fails on the Kepler card, so the stream is encoded on the CPU. See [docs/setup.md](docs/setup.md).

## Plan

1. Home network first: Sunshine + Moonlight, test latency and quality.
2. Own tooling: wake-on-LAN, `hcg play <game>`, status checks.
3. Away from home: Tailscale between laptop and desktop.
