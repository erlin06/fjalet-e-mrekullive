#!/usr/bin/env python3
"""
Assembles the complete, self-contained Fjalët e Mrekullive v2 web app:
- Classic Albanian Login / Sign-Up / Guest gate screen before entering the game
- 1,000+ to Infinity (∞) deterministic Albanian crossword levels (1,612 unique wheels + endless layouts)
- 4,880 Standard Albanian + Toskërisht + 605 tagged Southern Albanian Folklore words (virtually zero Gheg)
- 10 Southern Albanian Wonder Chapters with bespoke layered inline SVG landscapes
- Zero coins anywhere — 100% free Undo (Kthe mbrapsht), Hint (Ndihmë), and Shuffle (Përziej)
"""

import json

with open("/home/antigravity/fjalet-e-mrekullive/dictionary.json", "r", encoding="utf-8") as f:
    DICT = json.load(f)

DICT_WORDS_STR = "|".join(DICT["words"])
DICT_FOLK_STR = "|".join(DICT["folklore"])
DICT_SEEDS_STR = "|".join(DICT["seeds"])

HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="sq">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover" />
  <meta name="theme-color" content="#2d1a12" />
  <meta name="apple-mobile-web-app-capable" content="yes" />
  <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent" />
  <title>Fjalët e Mrekullive — Lojë me Fjalë Shqip (1000+ Nivele • Pa Coins)</title>
  <meta name="description" content="Lojë me fjalë si Words of Wonders në shqipe standarde dhe folklor të Jugut (toskërisht) — mbi 1,000 nivele deri në pafundësi, pa coins dhe me kthim mbrapsht falas!" />

  <!-- Open Graph / WhatsApp Preview -->
  <meta property="og:type" content="website" />
  <meta property="og:url" content="https://fjalet-e-mrekullive.vercel.app/" />
  <meta property="og:title" content="Fjalët e Mrekullive — Lojë me Fjalë Shqip (∞ Nivele)" />
  <meta property="og:description" content="Mbi 1,000 nivele pafund në shqipe standarde & folklorin e Jugut! Pa coins, pa reklama, me kthim mbrapsht plotësisht falas." />
  <meta property="og:image" content="https://fjalet-e-mrekullive.vercel.app/og-cover.jpg" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="675" />
  <meta name="twitter:card" content="summary_large_image" />
  __MANIFEST_LINK__
  <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='16' fill='%23df6d27'/%3E%3Crect x='8' y='8' width='48' height='48' rx='11' fill='%23fff8ea'/%3E%3Ctext x='32' y='44' font-family='Arial,sans-serif' font-size='34' font-weight='900' text-anchor='middle' fill='%23381e10'%3EF%3C/text%3E%3C/svg%3E" />

  <style>
    :root {
      --bg-top: #5e2c1c;
      --bg-mid: #b65d35;
      --bg-bot: #271710;
      --accent: #e0722f;
      --accent-bright: #f59e0b;
      --accent-dark: #9c4014;
      --tile-bg: #fff8ea;
      --tile-bg-2: #f4dfb4;
      --tile-ink: #381e10;
      --tile-shadow: #c29555;
      --tile-empty-bg: rgba(255, 249, 238, 0.22);
      --tile-empty-border: rgba(255, 248, 232, 0.48);
      --wheel-border: rgba(255, 255, 255, 0.74);
      --node-ink: #331c0f;
      --node-active-ink: #ffffff;
      --glass: rgba(28, 17, 12, 0.44);
      --glass-border: rgba(255, 245, 230, 0.24);
      --text-light: #fff9f0;
      --tile-size: 42px;
      --tile-gap: 5px;
      --wheel-size: 232px;
      --node-size: 52px;
      --safe-top: env(safe-area-inset-top, 0px);
      --safe-bot: env(safe-area-inset-bottom, 0px);
    }

    /* 10 Southern Albanian Wonder Palettes */
    body[data-theme="1"] { --bg-top:#5c2a1b; --bg-mid:#c56c3b; --bg-bot:#24140d; --accent:#df6d27; --accent-bright:#f7a623; --accent-dark:#983d12; }
    body[data-theme="2"] { --bg-top:#0f4c75; --bg-mid:#2c8da8; --bg-bot:#0c2c3d; --accent:#0ea5a4; --accent-bright:#38bdf8; --accent-dark:#0f766e; }
    body[data-theme="3"] { --bg-top:#4b2d3c; --bg-mid:#9c5750; --bg-bot:#23161b; --accent:#c95843; --accent-bright:#f2995a; --accent-dark:#873225; }
    body[data-theme="4"] { --bg-top:#19423a; --bg-mid:#3f8a73; --bg-bot:#102521; --accent:#2e8b57; --accent-bright:#5ec287; --accent-dark:#1d5d3a; }
    body[data-theme="5"] { --bg-top:#4f2e1d; --bg-mid:#b5743c; --bg-bot:#23150e; --accent:#d97706; --accent-bright:#fbbf24; --accent-dark:#92400e; }
    body[data-theme="6"] { --bg-top:#0c3a54; --bg-mid:#1f7a8c; --bg-bot:#08202e; --accent:#0284c7; --accent-bright:#38bdf8; --accent-dark:#075985; }
    body[data-theme="7"] { --bg-top:#54281e; --bg-mid:#a45435; --bg-bot:#22120d; --accent:#c2410c; --accent-bright:#fb923c; --accent-dark:#7c2d12; }
    body[data-theme="8"] { --bg-top:#401a24; --bg-mid:#a63d33; --bg-bot:#1d0e12; --accent:#cf3d2e; --accent-bright:#f59e0b; --accent-dark:#8e2318; }
    body[data-theme="9"] { --bg-top:#10394d; --bg-mid:#1d7c7a; --bg-bot:#0b232b; --accent:#0d9488; --accent-bright:#2dd4bf; --accent-dark:#115e59; }
    body[data-theme="10"] { --bg-top:#2c3654; --bg-mid:#6e688a; --bg-bot:#171a29; --accent:#d97706; --accent-bright:#fbbf24; --accent-dark:#92400e; }

    * {
      box-sizing: border-box;
      -webkit-tap-highlight-color: transparent;
      user-select: none;
      -webkit-user-select: none;
    }

    input, textarea {
      user-select: text;
      -webkit-user-select: text;
    }

    html, body {
      margin: 0;
      padding: 0;
      width: 100%;
      height: 100%;
      overflow: hidden;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
      color: var(--text-light);
      background: linear-gradient(180deg, var(--bg-top) 0%, var(--bg-mid) 52%, var(--bg-bot) 100%);
      transition: background 0.6s ease;
      overscroll-behavior: none;
    }

    /* Scenic full-bleed SVG backdrop */
    .scenic-bg {
      position: fixed;
      inset: 0;
      z-index: 0;
      overflow: hidden;
      pointer-events: none;
    }

    .scenic-bg svg {
      width: 100%;
      height: 100%;
      display: block;
      object-fit: cover;
    }

    .scenic-vignette {
      position: fixed;
      inset: 0;
      z-index: 1;
      pointer-events: none;
      background:
        radial-gradient(circle at 50% 24%, rgba(255, 240, 210, 0.08) 0%, rgba(16, 10, 8, 0.36) 76%),
        linear-gradient(180deg, rgba(16, 10, 8, 0.38) 0%, rgba(16, 10, 8, 0.1) 26%, rgba(16, 10, 8, 0.25) 68%, rgba(12, 8, 6, 0.72) 100%);
    }

    /* =====================================================================
       CLASSIC LOGIN GATE SCREEN (BEFORE ENTERING THE GAME)
    ===================================================================== */
    .auth-screen {
      position: fixed;
      inset: 0;
      z-index: 50;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: calc(16px + var(--safe-top)) 16px calc(16px + var(--safe-bot));
      overflow-y: auto;
      background: rgba(18, 10, 7, 0.32);
      backdrop-filter: blur(5px);
      -webkit-backdrop-filter: blur(5px);
      transition: opacity 0.3s ease, visibility 0.3s ease;
    }

    .auth-screen.hidden {
      opacity: 0;
      visibility: hidden;
      pointer-events: none;
    }

    .auth-card {
      width: 100%;
      max-width: 392px;
      border-radius: 28px;
      background: linear-gradient(180deg, rgba(255, 250, 241, 0.96) 0%, rgba(247, 234, 212, 0.96) 100%);
      color: #2f1b10;
      padding: 24px 20px 20px;
      border: 2px solid rgba(255, 255, 255, 0.88);
      box-shadow: 0 28px 65px rgba(0, 0, 0, 0.48);
      animation: modalPop 0.32s cubic-bezier(0.34, 1.56, 0.64, 1);
    }

    .auth-brand {
      text-align: center;
      margin-bottom: 16px;
    }

    .auth-tiles-logo {
      display: inline-flex;
      gap: 6px;
      margin-bottom: 10px;
    }

    .mini-logo-tile {
      width: 38px;
      height: 38px;
      border-radius: 10px;
      background: linear-gradient(180deg, #fffdf8 0%, #f4ddb0 100%);
      border: 1.5px solid #ffffff;
      box-shadow: 0 4px 0 #c29555, 0 6px 12px rgba(56, 30, 16, 0.22);
      color: #381e10;
      font-size: 20px;
      font-weight: 900;
      display: flex;
      align-items: center;
      justify-content: center;
    }

    .mini-logo-tile:nth-child(2) { transform: translateY(-3px) rotate(-3deg); }
    .mini-logo-tile:nth-child(4) { transform: translateY(-2px) rotate(3deg); }

    .auth-title {
      margin: 0;
      font-size: 23px;
      font-weight: 900;
      color: #2f1b10;
      letter-spacing: -0.01em;
    }

    .auth-subtitle {
      margin: 4px 0 0;
      font-size: 12.5px;
      font-weight: 700;
      color: #7c4d2d;
    }

    .auth-tabs {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 6px;
      padding: 4px;
      border-radius: 14px;
      background: rgba(138, 86, 40, 0.12);
      margin-bottom: 15px;
    }

    .auth-tab {
      height: 38px;
      border: none;
      border-radius: 11px;
      background: transparent;
      color: #6b462c;
      font-size: 14px;
      font-weight: 800;
      cursor: pointer;
      transition: background 0.18s ease, color 0.18s ease, box-shadow 0.18s ease;
    }

    .auth-tab.active {
      background: #ffffff;
      color: #2f1b10;
      box-shadow: 0 3px 10px rgba(47, 27, 16, 0.12);
    }

    .auth-form {
      display: flex;
      flex-direction: column;
      gap: 11px;
    }

    .field-group {
      display: flex;
      flex-direction: column;
      gap: 5px;
    }

    .field-label {
      font-size: 12.5px;
      font-weight: 800;
      color: #4a2a16;
      padding-left: 2px;
    }

    .input-wrap {
      position: relative;
      display: flex;
      align-items: center;
    }

    .auth-input {
      width: 100%;
      height: 44px;
      padding: 0 14px;
      border-radius: 13px;
      border: 1.5px solid rgba(138, 86, 40, 0.25);
      background: #ffffff;
      color: #2f1b10;
      font-size: 15px;
      font-weight: 600;
      outline: none;
      transition: border-color 0.15s ease, box-shadow 0.15s ease;
    }

    .auth-input:focus {
      border-color: var(--accent);
      box-shadow: 0 0 0 3px rgba(224, 114, 47, 0.18);
    }

    .pwd-toggle {
      position: absolute;
      right: 8px;
      width: 34px;
      height: 34px;
      border: none;
      border-radius: 9px;
      background: transparent;
      color: #7c4d2d;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 16px;
    }

    .auth-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 12.5px;
      font-weight: 700;
      color: #6b462c;
      margin-top: 1px;
    }

    .remember-lbl {
      display: inline-flex;
      align-items: center;
      gap: 7px;
      cursor: pointer;
    }

    .remember-lbl input {
      width: 16px;
      height: 16px;
      accent-color: var(--accent);
      cursor: pointer;
    }

    .auth-error {
      display: none;
      padding: 9px 12px;
      border-radius: 12px;
      background: #fef2f2;
      border: 1px solid #fecaca;
      color: #b91c1c;
      font-size: 12.5px;
      font-weight: 700;
      line-height: 1.35;
    }

    .auth-error.show {
      display: block;
    }

    .auth-divider {
      display: flex;
      align-items: center;
      gap: 10px;
      margin: 13px 0 11px;
      color: #8c6244;
      font-size: 12px;
      font-weight: 700;
    }

    .auth-divider::before,
    .auth-divider::after {
      content: "";
      flex: 1;
      height: 1px;
      background: rgba(138, 86, 40, 0.2);
    }

    .btn-guest {
      width: 100%;
      height: 43px;
      border-radius: 13px;
      border: 1.5px solid rgba(138, 86, 40, 0.26);
      background: rgba(255, 255, 255, 0.82);
      color: #3b2012;
      font-size: 14px;
      font-weight: 800;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      transition: background 0.15s ease, transform 0.12s ease;
    }

    .btn-guest:active {
      transform: scale(0.98);
    }

    .auth-badges {
      display: flex;
      justify-content: center;
      flex-wrap: wrap;
      gap: 6px;
      margin-top: 13px;
    }

    .auth-chip {
      font-size: 11px;
      font-weight: 800;
      padding: 4px 9px;
      border-radius: 999px;
      background: rgba(224, 114, 47, 0.11);
      color: #8a3d12;
    }

    /* =====================================================================
       MAIN GAME STAGE (MOBILE-FIRST, ZERO OVERFLOW, ZERO COINS)
    ===================================================================== */
    .app-shell {
      position: relative;
      z-index: 2;
      width: 100%;
      max-width: 470px;
      height: 100dvh;
      margin: 0 auto;
      display: flex;
      flex-direction: column;
      padding: calc(10px + var(--safe-top)) 14px calc(12px + var(--safe-bot));
      gap: 6px;
    }

    .top-bar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 6px;
      flex-shrink: 0;
    }

    .pill-btn {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 5px;
      height: 38px;
      padding: 0 11px;
      border-radius: 999px;
      border: 1px solid var(--glass-border);
      background: var(--glass);
      backdrop-filter: blur(10px);
      -webkit-backdrop-filter: blur(10px);
      color: var(--text-light);
      font-size: 13px;
      font-weight: 750;
      letter-spacing: 0.01em;
      cursor: pointer;
      transition: transform 0.14s ease, background 0.18s ease;
      box-shadow: 0 4px 14px rgba(0, 0, 0, 0.22);
      white-space: nowrap;
    }

    .pill-btn:active {
      transform: scale(0.95);
    }

    .icon-btn {
      width: 38px;
      height: 38px;
      padding: 0;
      flex-shrink: 0;
    }

    .avatar-dot {
      width: 22px;
      height: 22px;
      border-radius: 50%;
      background: linear-gradient(180deg, var(--accent-bright), var(--accent));
      color: #fff;
      font-size: 11.5px;
      font-weight: 900;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }

    .top-right-group {
      display: flex;
      align-items: center;
      gap: 6px;
    }

    .wonder-header {
      flex: 1;
      min-width: 0;
      text-align: center;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 2px;
    }

    .wonder-title {
      font-size: 14.5px;
      font-weight: 850;
      letter-spacing: 0.01em;
      color: #fffaf2;
      text-shadow: 0 2px 8px rgba(0, 0, 0, 0.52);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
      max-width: 100%;
    }

    .chapter-sub-pill {
      font-size: 10.5px;
      font-weight: 700;
      color: rgba(255, 247, 232, 0.85);
      text-shadow: 0 1px 4px rgba(0, 0, 0, 0.5);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
      max-width: 100%;
    }

    /* Crossword board container */
    .board-stage {
      flex: 1;
      min-height: 0;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 2px;
      position: relative;
    }

    .board-grid {
      display: grid;
      gap: var(--tile-gap);
      padding: 9px;
      border-radius: 20px;
      background: rgba(20, 12, 9, 0.22);
      backdrop-filter: blur(4px);
      -webkit-backdrop-filter: blur(4px);
      border: 1px solid rgba(255, 248, 236, 0.15);
      box-shadow: 0 12px 32px rgba(0, 0, 0, 0.22);
    }

    .cell-spacer {
      width: var(--tile-size);
      height: var(--tile-size);
      pointer-events: none;
    }

    .tile {
      width: var(--tile-size);
      height: var(--tile-size);
      border-radius: calc(var(--tile-size) * 0.22);
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: calc(var(--tile-size) * 0.56);
      font-weight: 850;
      position: relative;
      transition: transform 0.2s cubic-bezier(0.34, 1.56, 0.64, 1), background 0.2s ease;
    }

    .tile.hidden {
      background: var(--tile-empty-bg);
      border: 1.5px solid var(--tile-empty-border);
      color: transparent;
      box-shadow: inset 0 2px 5px rgba(0, 0, 0, 0.18), 0 3px 6px rgba(0, 0, 0, 0.14);
      cursor: pointer;
    }

    .tile.hidden:hover {
      background: rgba(255, 249, 238, 0.34);
      border-color: rgba(255, 249, 238, 0.78);
    }

    .tile.revealed {
      background: linear-gradient(180deg, var(--tile-bg) 0%, var(--tile-bg-2) 100%);
      border: 1.5px solid rgba(255, 255, 255, 0.85);
      color: var(--tile-ink);
      box-shadow: 0 4px 0 var(--tile-shadow), 0 6px 12px rgba(0, 0, 0, 0.26), inset 0 1px 0 rgba(255, 255, 255, 0.9);
      cursor: default;
    }

    .tile.revealed.hinted {
      background: linear-gradient(180deg, #fffbeb 0%, #fde68a 100%);
      border-color: #f59e0b;
      box-shadow: 0 4px 0 #d97706, 0 6px 14px rgba(245, 158, 11, 0.34);
    }

    .tile.pop { animation: tilePop 0.42s cubic-bezier(0.34, 1.56, 0.64, 1); }
    .tile.pulse-dup { animation: tilePulse 0.45s ease; }
    .tile.undo-flash { animation: tileUndo 0.32s ease; }

    @keyframes tilePop {
      0% { transform: scale(0.62) rotateY(-65deg); }
      65% { transform: scale(1.12) rotateY(8deg); }
      100% { transform: scale(1) rotateY(0); }
    }
    @keyframes tilePulse {
      0%, 100% { transform: scale(1); }
      45% { transform: scale(1.11); filter: brightness(1.18); }
    }
    @keyframes tileUndo {
      0% { transform: scale(1.08); background: rgba(251, 191, 36, 0.45); }
      100% { transform: scale(1); }
    }

    /* Preview & Toast strip */
    .preview-strip {
      height: 42px;
      flex-shrink: 0;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      position: relative;
    }

    .word-preview {
      min-height: 36px;
      padding: 5px 17px;
      border-radius: 999px;
      background: linear-gradient(180deg, var(--accent-bright), var(--accent));
      color: #ffffff;
      font-size: 18.5px;
      font-weight: 850;
      letter-spacing: 0.14em;
      text-indent: 0.14em;
      box-shadow: 0 5px 16px rgba(0, 0, 0, 0.32);
      display: inline-flex;
      align-items: center;
      justify-content: center;
      opacity: 0;
      transform: scale(0.86);
      pointer-events: none;
      transition: opacity 0.14s ease, transform 0.16s cubic-bezier(0.34, 1.56, 0.64, 1);
    }

    .word-preview.visible { opacity: 1; transform: scale(1); }
    .word-preview.shake { animation: shakeX 0.36s ease; background: linear-gradient(180deg, #ef4444, #b91c1c); }
    .word-preview.success { background: linear-gradient(180deg, #22c55e, #15803d); }
    .word-preview.bonus { background: linear-gradient(180deg, #f59e0b, #b45309); }
    .word-preview.folk { background: linear-gradient(180deg, #d97706, #9a3412); }

    @keyframes shakeX {
      0%, 100% { transform: translateX(0); }
      22% { transform: translateX(-8px); }
      46% { transform: translateX(7px); }
      70% { transform: translateX(-5px); }
    }

    .tap-submit-btn {
      height: 35px;
      padding: 0 13px;
      border-radius: 999px;
      border: 1.5px solid rgba(255, 255, 255, 0.72);
      background: linear-gradient(180deg, #22c55e, #15803d);
      color: #fff;
      font-size: 13px;
      font-weight: 800;
      cursor: pointer;
      display: none;
      align-items: center;
      gap: 4px;
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.28);
    }

    .tap-submit-btn.show { display: inline-flex; }

    .toast-pill {
      position: absolute;
      left: 50%;
      transform: translateX(-50%) translateY(6px);
      padding: 6px 14px;
      border-radius: 999px;
      background: rgba(24, 15, 10, 0.88);
      border: 1px solid rgba(255, 245, 230, 0.28);
      color: #fff8ed;
      font-size: 12.5px;
      font-weight: 750;
      white-space: nowrap;
      max-width: 92vw;
      overflow: hidden;
      text-overflow: ellipsis;
      opacity: 0;
      pointer-events: none;
      transition: opacity 0.2s ease, transform 0.2s ease;
      box-shadow: 0 6px 18px rgba(0, 0, 0, 0.34);
      z-index: 4;
    }

    .toast-pill.show { opacity: 1; transform: translateX(-50%) translateY(0); }

    /* Bottom Controls & Wheel (All Free — ZERO Coins) */
    .wheel-deck {
      flex-shrink: 0;
      display: grid;
      grid-template-columns: 66px 1fr 66px;
      align-items: center;
      justify-items: center;
      gap: 4px;
      padding-bottom: 4px;
    }

    .side-col {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 13px;
    }

    .action-btn {
      width: 58px;
      min-height: 58px;
      padding: 6px 4px;
      border-radius: 18px;
      border: 1.5px solid rgba(255, 248, 236, 0.34);
      background: rgba(28, 17, 12, 0.5);
      backdrop-filter: blur(10px);
      -webkit-backdrop-filter: blur(10px);
      color: #fffaf2;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 3px;
      cursor: pointer;
      position: relative;
      box-shadow: 0 6px 16px rgba(0, 0, 0, 0.28);
      transition: transform 0.14s ease, opacity 0.2s ease;
    }

    .action-btn:active { transform: scale(0.92); }

    .action-btn.primary-undo {
      background: linear-gradient(180deg, rgba(255, 248, 236, 0.22), rgba(28, 17, 12, 0.56));
      border-color: rgba(251, 191, 36, 0.68);
    }

    .action-btn:disabled { opacity: 0.44; cursor: not-allowed; transform: none; }
    .action-btn svg { width: 22px; height: 22px; stroke: currentColor; fill: none; stroke-width: 2.3; stroke-linecap: round; stroke-linejoin: round; }
    .action-label { font-size: 10.5px; font-weight: 750; line-height: 1; }

    .count-badge {
      position: absolute;
      top: -6px;
      right: -6px;
      min-width: 21px;
      height: 21px;
      padding: 0 5px;
      border-radius: 999px;
      background: var(--accent);
      border: 2px solid #fffaf0;
      color: #ffffff;
      font-size: 11px;
      font-weight: 800;
      display: flex;
      align-items: center;
      justify-content: center;
      box-shadow: 0 2px 6px rgba(0, 0, 0, 0.28);
    }

    .count-badge.hidden { display: none; }

    .wheel-wrap {
      position: relative;
      width: var(--wheel-size);
      height: var(--wheel-size);
      border-radius: 50%;
      background: radial-gradient(circle at 35% 28%, rgba(255, 253, 247, 0.94), rgba(246, 232, 206, 0.85));
      border: 3px solid var(--wheel-border);
      box-shadow: 0 14px 34px rgba(0, 0, 0, 0.36), inset 0 2px 10px rgba(255, 255, 255, 0.85), inset 0 -4px 12px rgba(138, 86, 40, 0.16);
      touch-action: none;
      flex-shrink: 0;
    }

    .wheel-lines {
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      pointer-events: none;
      z-index: 2;
      overflow: visible;
    }

    .wheel-center-btn {
      position: absolute;
      left: 50%;
      top: 50%;
      transform: translate(-50%, -50%);
      width: 42px;
      height: 42px;
      border-radius: 50%;
      border: 1.5px solid rgba(120, 68, 32, 0.18);
      background: rgba(255, 250, 240, 0.72);
      color: rgba(84, 46, 24, 0.76);
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      z-index: 1;
    }

    .wheel-center-btn svg { width: 18px; height: 18px; stroke: currentColor; fill: none; stroke-width: 2.2; stroke-linecap: round; stroke-linejoin: round; }

    .letter-node {
      position: absolute;
      width: var(--node-size);
      height: var(--node-size);
      border-radius: 50%;
      transform: translate(-50%, -50%);
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 25px;
      font-weight: 850;
      color: var(--node-ink);
      background: radial-gradient(circle at 35% 30%, #ffffff, #f7ebd4);
      border: 2px solid rgba(162, 114, 62, 0.24);
      box-shadow: 0 4px 0 rgba(162, 114, 62, 0.32), 0 6px 12px rgba(0, 0, 0, 0.16);
      cursor: pointer;
      z-index: 3;
      transition: left 0.28s cubic-bezier(0.34, 1.56, 0.64, 1), top 0.28s cubic-bezier(0.34, 1.56, 0.64, 1), transform 0.14s cubic-bezier(0.34, 1.56, 0.64, 1), background 0.12s ease, color 0.12s ease;
      touch-action: none;
    }

    .letter-node.size-7 {
      width: 46px;
      height: 46px;
      font-size: 21px;
    }

    .letter-node.selected {
      background: linear-gradient(180deg, var(--accent-bright), var(--accent));
      color: var(--node-active-ink);
      border-color: #ffffff;
      transform: translate(-50%, -50%) scale(1.13);
      box-shadow: 0 4px 0 var(--accent-dark), 0 8px 18px rgba(0, 0, 0, 0.3), 0 0 0 4px rgba(255, 255, 255, 0.38);
    }

    .footer-tip {
      text-align: center;
      font-size: 11px;
      font-weight: 650;
      color: rgba(255, 248, 236, 0.74);
      text-shadow: 0 1px 4px rgba(0, 0, 0, 0.52);
      flex-shrink: 0;
    }

    /* Modals */
    .modal-backdrop {
      position: fixed;
      inset: 0;
      z-index: 35;
      background: rgba(14, 9, 6, 0.68);
      backdrop-filter: blur(7px);
      -webkit-backdrop-filter: blur(7px);
      display: none;
      align-items: center;
      justify-content: center;
      padding: 16px;
    }

    .modal-backdrop.open { display: flex; }

    .modal-card {
      width: 100%;
      max-width: 416px;
      max-height: 85dvh;
      overflow-y: auto;
      border-radius: 26px;
      background: linear-gradient(180deg, #fffaf1 0%, #f7ebd7 100%);
      color: #2f1b10;
      padding: 20px 18px 18px;
      box-shadow: 0 24px 60px rgba(0, 0, 0, 0.45);
      border: 2px solid rgba(255, 255, 255, 0.85);
      animation: modalPop 0.24s cubic-bezier(0.34, 1.56, 0.64, 1);
    }

    @keyframes modalPop {
      from { transform: scale(0.92) translateY(12px); opacity: 0; }
      to { transform: scale(1) translateY(0); opacity: 1; }
    }

    .modal-head {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      margin-bottom: 13px;
    }

    .modal-title { margin: 0; font-size: 19px; font-weight: 850; color: #2f1b10; }

    .modal-close {
      width: 34px;
      height: 34px;
      border-radius: 50%;
      border: none;
      background: rgba(47, 27, 16, 0.1);
      color: #2f1b10;
      font-size: 17px;
      font-weight: 800;
      cursor: pointer;
    }

    /* Jump to any level (1..∞) bar inside Levels modal */
    .jump-bar {
      display: flex;
      gap: 7px;
      margin-bottom: 10px;
    }

    .jump-input {
      flex: 1;
      height: 40px;
      padding: 0 12px;
      border-radius: 12px;
      border: 1.5px solid rgba(138, 86, 40, 0.28);
      background: #ffffff;
      color: #2f1b10;
      font-size: 14px;
      font-weight: 700;
      outline: none;
    }

    .jump-btn {
      height: 40px;
      padding: 0 14px;
      border-radius: 12px;
      border: none;
      background: linear-gradient(180deg, var(--accent-bright), var(--accent));
      color: #fff;
      font-size: 13.5px;
      font-weight: 800;
      cursor: pointer;
    }

    .quick-jumps {
      display: flex;
      gap: 6px;
      flex-wrap: wrap;
      margin-bottom: 12px;
    }

    .quick-chip {
      padding: 5px 10px;
      border-radius: 999px;
      border: 1px solid rgba(138, 86, 40, 0.24);
      background: rgba(255, 255, 255, 0.8);
      color: #4f2c16;
      font-size: 12px;
      font-weight: 800;
      cursor: pointer;
    }

    .page-nav {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      margin-bottom: 10px;
      font-size: 12.5px;
      font-weight: 800;
      color: #6b462c;
    }

    .page-btn {
      height: 32px;
      padding: 0 11px;
      border-radius: 10px;
      border: 1px solid rgba(138, 86, 40, 0.25);
      background: #fff;
      color: #3b2012;
      font-size: 12.5px;
      font-weight: 800;
      cursor: pointer;
    }

    .page-btn:disabled { opacity: 0.4; cursor: not-allowed; }

    .chapter-card {
      background: rgba(255, 255, 255, 0.74);
      border: 1px solid rgba(138, 86, 40, 0.16);
      border-radius: 16px;
      padding: 11px;
      margin-bottom: 9px;
    }

    .chapter-card-head {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 8px;
    }

    .chapter-name { font-size: 14px; font-weight: 800; color: #3b2012; }
    .chapter-sub { font-size: 11px; font-weight: 700; color: #8c5a37; }

    .level-pills {
      display: grid;
      grid-template-columns: repeat(5, 1fr);
      gap: 6px;
    }

    .level-pill {
      height: 36px;
      border-radius: 10px;
      border: 1.5px solid rgba(138, 86, 40, 0.22);
      background: #fffdf9;
      color: #3b2012;
      font-size: 12.5px;
      font-weight: 800;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
    }

    .level-pill.completed { background: #dcfce7; border-color: #22c55e; color: #166534; }
    .level-pill.current { background: linear-gradient(180deg, var(--accent-bright), var(--accent)); border-color: var(--accent-dark); color: #ffffff; }

    .bonus-chips { display: flex; flex-wrap: wrap; gap: 7px; margin: 10px 0 14px; }
    .bonus-chip { padding: 5px 11px; border-radius: 999px; background: #fef3c7; border: 1px solid #f59e0b; color: #92400e; font-weight: 800; font-size: 13px; }
    .bonus-chip.folk-chip { background: #ffedd5; border-color: #ea580c; color: #9a3412; }
    .bonus-empty { padding: 15px; border-radius: 14px; background: rgba(138, 86, 40, 0.08); color: #6d472c; font-size: 13.5px; line-height: 1.45; text-align: center; margin-bottom: 12px; }

    .win-badge { width: 66px; height: 66px; margin: 0 auto 10px; border-radius: 50%; background: linear-gradient(180deg, #fde047, #f59e0b); display: flex; align-items: center; justify-content: center; font-size: 32px; box-shadow: 0 8px 22px rgba(245, 158, 11, 0.38); }
    .win-center { text-align: center; }
    .win-sub { margin: 6px 0 15px; color: #6b462c; font-size: 13.5px; line-height: 1.45; }
    .win-stats { display: grid; grid-template-columns: 1fr 1fr; gap: 9px; margin-bottom: 15px; }
    .win-stat { background: rgba(255, 255, 255, 0.82); border: 1px solid rgba(138, 86, 40, 0.14); border-radius: 14px; padding: 10px; }
    .win-stat-num { font-size: 21px; font-weight: 850; color: #2f1b10; }
    .win-stat-lbl { font-size: 11px; font-weight: 700; color: #7c5236; }

    .btn-primary {
      width: 100%;
      height: 46px;
      border-radius: 14px;
      border: none;
      background: linear-gradient(180deg, var(--accent-bright), var(--accent));
      color: #ffffff;
      font-size: 15.5px;
      font-weight: 800;
      cursor: pointer;
      box-shadow: 0 4px 0 var(--accent-dark), 0 8px 18px rgba(0, 0, 0, 0.2);
      transition: transform 0.12s ease;
    }

    .btn-primary:active { transform: translateY(2px); }

    .win-secondary-row { display: grid; grid-template-columns: 1fr 1fr; gap: 9px; margin-top: 10px; }
    .btn-secondary { height: 42px; border-radius: 13px; border: 1.5px solid rgba(138, 86, 40, 0.24); background: #ffffff; color: #3b2012; font-size: 13px; font-weight: 800; cursor: pointer; display: inline-flex; align-items: center; justify-content: center; gap: 6px; }
    .btn-whatsapp { background: #ecfdf5; border-color: #16a34a; color: #15803d; }
    .btn-danger { background: #fef2f2; border-color: #fca5a5; color: #b91c1c; width: 100%; margin-top: 10px; }

    .help-list { margin: 0 0 15px; padding: 0; list-style: none; display: flex; flex-direction: column; gap: 9px; }
    .help-item { display: flex; gap: 10px; align-items: flex-start; background: rgba(255, 255, 255, 0.74); padding: 10px 12px; border-radius: 14px; border: 1px solid rgba(138, 86, 40, 0.14); font-size: 13px; line-height: 1.45; color: #3f2414; }
    .help-ico { font-size: 18px; line-height: 1.2; flex-shrink: 0; }

    #confettiCanvas { position: fixed; inset: 0; width: 100%; height: 100%; pointer-events: none; z-index: 45; }

    @media (max-height: 700px) {
      :root { --wheel-size: 204px; --node-size: 46px; }
      .letter-node { font-size: 21px; }
      .letter-node.size-7 { width: 41px; height: 41px; font-size: 18px; }
      .preview-strip { height: 36px; }
      .action-btn { width: 54px; min-height: 52px; }
      .footer-tip { display: none; }
    }
    @media (max-width: 360px) {
      :root { --wheel-size: 202px; --node-size: 46px; }
      .wheel-deck { grid-template-columns: 58px 1fr 58px; }
      .action-btn { width: 54px; min-height: 54px; }
    }
  </style>
</head>
<body data-theme="1">

  <div class="scenic-bg" id="scenicBg" aria-hidden="true"></div>
  <div class="scenic-vignette" aria-hidden="true"></div>
  <canvas id="confettiCanvas" aria-hidden="true"></canvas>

  <!-- =====================================================================
       CLASSIC LOGIN / SIGN-UP GATE SCREEN
  ===================================================================== -->
  <section class="auth-screen" id="authScreen" aria-label="Hyrja në Fjalët e Mrekullive">
    <div class="auth-card">
      <div class="auth-brand">
        <div class="auth-tiles-logo" aria-hidden="true">
          <span class="mini-logo-tile">F</span>
          <span class="mini-logo-tile">J</span>
          <span class="mini-logo-tile">A</span>
          <span class="mini-logo-tile">L</span>
          <span class="mini-logo-tile">Ë</span>
        </div>
        <h1 class="auth-title">Fjalët e Mrekullive</h1>
        <p class="auth-subtitle">Shqipja Standarde &amp; Folklori i Jugut • ∞ Nivele</p>
      </div>

      <div class="auth-tabs" role="tablist">
        <button class="auth-tab active" id="tabLogin" type="button" role="tab" aria-selected="true">Hyr</button>
        <button class="auth-tab" id="tabRegister" type="button" role="tab" aria-selected="false">Regjistrohu</button>
      </div>

      <form class="auth-form" id="authForm" novalidate>
        <div class="field-group" id="nameFieldGroup" style="display:none">
          <label class="field-label" for="authDisplayName">Emri yt në lojë</label>
          <input class="auth-input" id="authDisplayName" type="text" autocomplete="name" placeholder="p.sh. Erlin, Era, Andi..." maxlength="28" />
        </div>

        <div class="field-group">
          <label class="field-label" for="authUsername">Emri i përdoruesit ose Email</label>
          <input class="auth-input" id="authUsername" type="text" autocomplete="username" placeholder="p.sh. erlin06 ose emri@email.com" required />
        </div>

        <div class="field-group">
          <label class="field-label" for="authPassword">Fjalëkalimi</label>
          <div class="input-wrap">
            <input class="auth-input" id="authPassword" type="password" autocomplete="current-password" placeholder="Të paktën 4 karaktere" style="padding-right:44px" required />
            <button class="pwd-toggle" id="btnTogglePwd" type="button" aria-label="Shfaq ose fshih fjalëkalimin">👁️</button>
          </div>
        </div>

        <div class="auth-row">
          <label class="remember-lbl">
            <input type="checkbox" id="authRemember" checked />
            <span>Më mbaj të kyçur</span>
          </label>
          <span style="color:#8c5a37">100% Falas • Pa Coins</span>
        </div>

        <div class="auth-error" id="authError" role="alert"></div>

        <button class="btn-primary" id="authSubmitBtn" type="submit">Hyr në Lojë →</button>
      </form>

      <div class="auth-divider">ose</div>

      <button class="btn-guest" id="btnGuestLogin" type="button">
        🚀 Vazhdo shpejt si Mysafir
      </button>

      <div class="auth-badges">
        <span class="auth-chip">♾️ 1000+ Nivele Pafund</span>
        <span class="auth-chip">🎶 Folklor i Jugut</span>
        <span class="auth-chip">↩️ Kthim Falas</span>
      </div>
    </div>
  </section>

  <!-- =====================================================================
       MAIN GAME STAGE (ZERO COINS ANYWHERE)
  ===================================================================== -->
  <main class="app-shell" id="gameShell" aria-hidden="true">
    <header class="top-bar">
      <button class="pill-btn" id="btnLevels" aria-label="Harta e Niveleve">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><polygon points="1 6 1 22 8 18 16 22 23 18 23 2 16 6 8 2 1 6"></polygon><line x1="8" y1="2" x2="8" y2="18"></line><line x1="16" y1="6" x2="16" y2="22"></line></svg>
        <span id="levelBadgeText">Niv. 1 / ∞</span>
      </button>

      <div class="wonder-header">
        <div class="wonder-title" id="wonderTitle">Kalaja e Beratit</div>
        <div class="chapter-sub-pill" id="chapterSub">Kapitulli 1 • Niveli 1/10</div>
      </div>

      <div class="top-right-group">
        <button class="pill-btn" id="btnProfile" aria-label="Profili im" title="Profili &amp; Dil" style="padding:0 9px 0 6px;">
          <span class="avatar-dot" id="profileInitial">M</span>
        </button>
        <button class="pill-btn icon-btn" id="btnSound" aria-label="Zëri" title="Zëri">
          <svg id="iconSoundOn" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"></polygon><path d="M15.54 8.46a5 5 0 0 1 0 7.07"></path><path d="M19.07 4.93a10 10 0 0 1 0 14.14"></path></svg>
          <svg id="iconSoundOff" style="display:none" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"></polygon><line x1="23" y1="9" x2="17" y2="15"></line><line x1="17" y1="9" x2="23" y2="15"></line></svg>
        </button>
        <button class="pill-btn icon-btn" id="btnHelp" aria-label="Si luhet" title="Si luhet">
          <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><path d="M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3"></path><line x1="12" y1="17" x2="12.01" y2="17"></line></svg>
        </button>
      </div>
    </header>

    <section class="board-stage" id="boardStage" aria-label="Fjalëkryqi">
      <div class="board-grid" id="boardGrid" role="grid"></div>
    </section>

    <section class="preview-strip" aria-live="polite">
      <div class="word-preview" id="wordPreview"></div>
      <button class="tap-submit-btn" id="btnTapSubmit" type="button">✓ Kontrollo</button>
      <div class="toast-pill" id="toastPill"></div>
    </section>

    <section class="wheel-deck" aria-label="Rrota e shkronjave dhe kontrollet">
      <div class="side-col">
        <button class="action-btn primary-undo" id="btnUndo" type="button" aria-label="Kthe mbrapsht lëvizjen" title="Kthe mbrapsht (falas)">
          <span class="count-badge hidden" id="undoBadge">0</span>
          <svg viewBox="0 0 24 24"><path d="M9 14L4 9l5-5"></path><path d="M20 20v-7a4 4 0 0 0-4-4H4"></path></svg>
          <span class="action-label">Kthe</span>
        </button>
        <button class="action-btn" id="btnBonus" type="button" aria-label="Fjalë Bonus" title="Fjalë Bonus">
          <span class="count-badge hidden" id="bonusBadge">0</span>
          <svg viewBox="0 0 24 24"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
          <span class="action-label">Bonus</span>
        </button>
      </div>

      <div class="wheel-wrap" id="wheelWrap">
        <svg class="wheel-lines" id="wheelLines" viewBox="0 0 232 232">
          <polyline id="wheelPoly" fill="none" stroke="#e06d24" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" stroke-opacity="0.88" points=""></polyline>
        </svg>
        <button class="wheel-center-btn" id="wheelCenterBtn" type="button" aria-label="Përziej shkronjat ose kontrollo" title="Përziej shkronjat">
          <svg viewBox="0 0 24 24"><polyline points="16 3 21 3 21 8"></polyline><line x1="4" y1="20" x2="21" y2="3"></line><polyline points="21 16 21 21 16 21"></polyline><line x1="15" y1="15" x2="21" y2="21"></line><line x1="4" y1="4" x2="9" y2="9"></line></svg>
        </button>
      </div>

      <div class="side-col">
        <button class="action-btn" id="btnShuffle" type="button" aria-label="Përziej shkronjat" title="Përziej shkronjat">
          <svg viewBox="0 0 24 24"><polyline points="23 4 23 10 17 10"></polyline><polyline points="1 20 1 14 7 14"></polyline><path d="M3.51 9a9 9 0 0 1 14.85-3.36L23 10M1 14l4.64 4.36A9 9 0 0 0 20.49 15"></path></svg>
          <span class="action-label">Përziej</span>
        </button>
        <button class="action-btn" id="btnHint" type="button" aria-label="Ndihmë falas" title="Zbulo 1 shkronjë falas">
          <svg viewBox="0 0 24 24"><path d="M9 18h6"></path><path d="M10 22h4"></path><path d="M12 2a7 7 0 0 0-4 12.7V17h8v-2.3A7 7 0 0 0 12 2z"></path></svg>
          <span class="action-label">Ndihmë</span>
        </button>
      </div>
    </section>

    <div class="footer-tip">Rrëshqit ose prek shkronjat • Kthimi mbrapsht &amp; ndihma 100% falas</div>
  </main>

  <!-- Modal: Infinite Levels & Southern Wonders Map -->
  <div class="modal-backdrop" id="modalLevels" role="dialog" aria-modal="true" aria-labelledby="levelsTitle">
    <div class="modal-card">
      <div class="modal-head">
        <h2 class="modal-title" id="levelsTitle">🗺️ Nivelet Pafund (1000+ ∞)</h2>
        <button class="modal-close" data-close="modalLevels" aria-label="Mbyll">✕</button>
      </div>
      <div class="jump-bar">
        <input class="jump-input" id="jumpLevelInput" type="number" min="1" max="999999" placeholder="Shko te niveli (p.sh. 1000)..." />
        <button class="jump-btn" id="btnJumpLevel" type="button">Shko →</button>
      </div>
      <div class="quick-jumps">
        <button class="quick-chip" type="button" data-qjump="1">Niv. 1</button>
        <button class="quick-chip" type="button" data-qjump="50">Niv. 50</button>
        <button class="quick-chip" type="button" data-qjump="250">Niv. 250</button>
        <button class="quick-chip" type="button" data-qjump="500">Niv. 500</button>
        <button class="quick-chip" type="button" data-qjump="1000">Niv. 1000</button>
        <button class="quick-chip" type="button" data-qjump="1500">Niv. 1500</button>
      </div>
      <div class="page-nav">
        <button class="page-btn" id="btnPrevPage" type="button">◀ Para</button>
        <span id="pageRangeLabel">Nivelet 1 – 50</span>
        <button class="page-btn" id="btnNextPage" type="button">Pas ▶</button>
      </div>
      <div id="levelsList"></div>
    </div>
  </div>

  <!-- Modal: Profile & Logout -->
  <div class="modal-backdrop" id="modalProfile" role="dialog" aria-modal="true" aria-labelledby="profileTitle">
    <div class="modal-card win-center">
      <div class="modal-head">
        <h2 class="modal-title" id="profileTitle">Profili i Lojtarit</h2>
        <button class="modal-close" data-close="modalProfile" aria-label="Mbyll">✕</button>
      </div>
      <div class="win-badge" id="profileAvatarBig" style="font-size:28px;font-weight:900;color:#2f1b10">M</div>
      <h3 style="margin:0 0 2px;font-size:18px;font-weight:850" id="profileNameText">Mysafir</h3>
      <p style="margin:0 0 14px;font-size:12.5px;font-weight:700;color:#7c5236" id="profileSubText">Llogari aktive lokale</p>
      <div class="win-stats">
        <div class="win-stat">
          <div class="win-stat-num" id="statCompleted">0</div>
          <div class="win-stat-lbl">Nivele të kaluara</div>
        </div>
        <div class="win-stat">
          <div class="win-stat-num" id="statFolklore">0</div>
          <div class="win-stat-lbl">🎶 Fjalë të Jugut</div>
        </div>
      </div>
      <button class="btn-primary" data-close="modalProfile" type="button">Vazhdo Lojën</button>
      <button class="btn-secondary btn-danger" id="btnLogout" type="button">🚪 Dil nga llogaria (Log Out)</button>
    </div>
  </div>

  <!-- Modal: Bonus Words -->
  <div class="modal-backdrop" id="modalBonus" role="dialog" aria-modal="true" aria-labelledby="bonusTitle">
    <div class="modal-card">
      <div class="modal-head">
        <h2 class="modal-title" id="bonusTitle">⭐ Fjalë Bonus</h2>
        <button class="modal-close" data-close="modalBonus" aria-label="Mbyll">✕</button>
      </div>
      <div id="bonusBody"></div>
      <button class="btn-primary" data-close="modalBonus" type="button">Vazhdo Lojën</button>
    </div>
  </div>

  <!-- Modal: How to Play -->
  <div class="modal-backdrop" id="modalHelp" role="dialog" aria-modal="true" aria-labelledby="helpTitle">
    <div class="modal-card">
      <div class="modal-head">
        <h2 class="modal-title" id="helpTitle">Si luhet Fjalët e Mrekullive</h2>
        <button class="modal-close" data-close="modalHelp" aria-label="Mbyll">✕</button>
      </div>
      <ul class="help-list">
        <li class="help-item">
          <span class="help-ico">♾️</span>
          <span><strong>Nivele deri në pafundësi (1,000+ ∞):</strong> Mbi 1,600 kombinime unike fjalësh shqipe që vazhdojnë pa fund — mund të kalosh edhe direkt te çdo nivel nga Harta!</span>
        </li>
        <li class="help-item">
          <span class="help-ico">🎶</span>
          <span><strong>Shqipe Standarde &amp; Folklor i Jugut:</strong> Fjalor i pasur në shqipe standarde dhe toskërisht me fjalë tradicionale jugore (<em>kaba, saze, gliko, lakror, sofrë, sokak, jelek, opinga, Vjosë, Berat, Përmet...</em>).</span>
        </li>
        <li class="help-item">
          <span class="help-ico">↩️</span>
          <span><strong>Kthe mbrapsht &amp; Ndihmë — 100% falas, pa coins:</strong> Prek <strong>Kthe</strong> sa herë të duash për të kthyer mbrapsht lëvizjen e fundit, ose prek <strong>Ndihmë</strong> / çdo kuti boshe falas.</span>
        </li>
      </ul>
      <button class="btn-primary" data-close="modalHelp" type="button">Kuptova, le të luajmë!</button>
    </div>
  </div>

  <!-- Modal: Level Complete -->
  <div class="modal-backdrop" id="modalWin" role="dialog" aria-modal="true" aria-labelledby="winTitle">
    <div class="modal-card win-center">
      <div class="win-badge" id="winEmoji">🏆</div>
      <h2 class="modal-title" id="winTitle">Bravo! Kalove Nivelin 1</h2>
      <p class="win-sub" id="winSub">Zbulove të gjitha fjalët!</p>
      <div class="win-stats">
        <div class="win-stat">
          <div class="win-stat-num" id="winWordsCount">5/5</div>
          <div class="win-stat-lbl">Fjalë të gjetura</div>
        </div>
        <div class="win-stat">
          <div class="win-stat-num" id="winBonusCount">0</div>
          <div class="win-stat-lbl">Fjalë Bonus</div>
        </div>
      </div>
      <button class="btn-primary" id="btnNextLevel" type="button">Niveli Tjetër →</button>
      <div class="win-secondary-row">
        <button class="btn-secondary btn-whatsapp" id="btnShareWa" type="button">📲 Ndaj në WhatsApp</button>
        <button class="btn-secondary" id="btnReplayLevel" type="button">↻ Luaj Përsëri</button>
      </div>
    </div>
  </div>

  <script>
    (() => {
      "use strict";

      /* =====================================================================
         1. EMBEDDED STANDARD ALBANIAN + TOSK + SOUTHERN FOLKLORE LEXICON
            (4,880 verified words • 605 Southern Folklore • 1,612 unique seeds)
      ===================================================================== */
      const RAW_WORDS = "__DICT_WORDS__";
      const RAW_FOLKLORE = "__DICT_FOLKLORE__";
      const RAW_SEEDS = "__DICT_SEEDS__";

      const WORDS = RAW_WORDS.split("|");
      const FOLK_SET = new Set(RAW_FOLKLORE.split("|"));
      const FOLK_BADGE_SET = new Set([
        "ISO","KABA","KABAJA","SAZE","SAZET","LLAUTË","LLAUTA","DAJRE","DAJRET",
        "FYELL","FYELLI","BILBIL","KËNGË","KËNGA","KËNGËT","VALLE","VALLET","VALLJA",
        "BEJTE","BEJTET","AVAZ","AVAZI","MELODI","VAJTIM","BESA","BESË","NUSE","NUSJA",
        "KRUSHQ","KRUSHK","DASMË","DASMA","KURBET","LODËR","LODRA","DAULLE","DEF","DEFI",
        "GLIKO","QIFQI","LAKROR","BYREK","BYREKU","OSHAF","KULAÇ","KULAÇI","RAKI","RAKIA",
        "VERË","VERA","SOFRË","SOFRA","SOFRËN","TEPSI","TEPSIA","IBRIK","IBRIKU","QYP","QYPI",
        "PAGUR","PAGURE","ULLI","ULLIRI","SHEGË","SHEGA","FIQ","FIKU","RRUSH","RRUSHI",
        "DHALLË","PETULL","TAVË","TAVA","ÇORBË","HALLVË","REVANI","GJIZË","SARMË","PEKMEZ","TURLI","MEZE",
        "SOKAK","SOKAKU","ÇARDAK","AVLLI","AVLLIA","KROI","KROJE","KROJET","ÇEZMË","ÇEZMA",
        "KALA","KALAJA","KALANË","QILIM","QILIMI","VELENXË","JELEK","JELEKU","OPINGA","OPINGË",
        "SHAMI","SHAMIA","BREZ","BREZI","FLORI","FUSTAN","XOKA","XOKË","PAZAR","PAZARI","MULLI",
        "VATRË","VATRA","OXHAK","OXHAKU","BAÇE","BAÇJA","VRESHT","KANDIL","FENER","SHTAMË","KAZAN",
        "BERAT","BERATI","VLORË","VLORA","KORÇË","KORÇA","PËRMET","PËRMETI","KSAMIL","KSAMILI",
        "HIMARË","HIMARA","VJOSË","VJOSA","OSUM","OSUMI","TOMOR","TOMORI","DEVOLL","LABËRI","LABËRIA",
        "MYZEQE","ÇAMËRI","SARANDA","DELVINA","BUTRINT","OHËR","OHRI","JON","JONI","FIERI","GRAMSH",
        "RRAP","RRAPI","SELVI","SELVIA","ÇINAR","ÇINARI","ÇUPË","ÇUPA","ÇUPAT","ÇUN","ÇUNI","ÇUNAT",
        "TOSKË","TOSKA","LAB","LABI","LABE","ÇAM","ÇAME","ÇAMI","ÇOBAN","KORÇAR","BERATAS","VLORJAK","MYZEQAR","NUSËRI","DASMOR"
      ]);
      const ALL_SEEDS = RAW_SEEDS.split("|");

      // 10 Southern Albanian Wonder Chapters (10 levels per chapter, cycling infinitely!)
      const SOUTHERN_WONDERS = [
        { theme: 1, name: "Kalaja e Beratit", subtitle: "Qyteti i një mbi një dritareve" },
        { theme: 2, name: "Ksamili & Butrinti", subtitle: "Perla e detit Jon" },
        { theme: 3, name: "Gjirokastra", subtitle: "Qyteti i gurtë dhe kabaja" },
        { theme: 4, name: "Vjosa & Përmeti", subtitle: "Qyteti i luleve dhe sazeve" },
        { theme: 5, name: "Korça & Voskopoja", subtitle: "Serenatat dhe tradita jugore" },
        { theme: 6, name: "Riviera e Himarës", subtitle: "Gjiret e kristalta të Jonit" },
        { theme: 7, name: "Osumi & Tomori", subtitle: "Mrekullia e Skraparit" },
        { theme: 8, name: "Vlora & Labëria", subtitle: "Isopolifonia dhe bregdeti" },
        { theme: 9, name: "Syri i Kaltër", subtitle: "Burimi magjik i Sarandës" },
        { theme: 10, name: "Pogradeci & Ohri", subtitle: "Bregu i qetë i liqenit" }
      ];

      function getChapterMeta(levelId) {
        const chapterNum = Math.floor((levelId - 1) / 10) + 1;
        const levelInChapter = ((levelId - 1) % 10) + 1;
        const wonder = SOUTHERN_WONDERS[(chapterNum - 1) % SOUTHERN_WONDERS.length];
        return {
          chapterNum,
          levelInChapter,
          theme: wonder.theme,
          name: wonder.name,
          subtitle: wonder.subtitle
        };
      }

      /* =====================================================================
         2. INFINITE DETERMINISTIC CROSSWORD ENGINE (LEVEL 1 -> 1,000+ -> ∞)
      ===================================================================== */
      function letterCounts(str) {
        const m = Object.create(null);
        for (let i = 0; i < str.length; i++) {
          const ch = str[i];
          m[ch] = (m[ch] || 0) + 1;
        }
        return m;
      }

      function canForm(wCnt, wheelCnt) {
        for (const ch in wCnt) {
          if ((wheelCnt[ch] || 0) < wCnt[ch]) return false;
        }
        return true;
      }

      const WORD_INDEX = WORDS.map(w => ({ w, len: w.length, cnt: letterCounts(w), folk: FOLK_SET.has(w) }));

      function mulberry32(seed) {
        let a = seed >>> 0;
        return function () {
          a |= 0; a = (a + 0x6D2B79F5) | 0;
          let t = Math.imul(a ^ (a >>> 15), 1 | a);
          t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
          return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
        };
      }

      function seededShuffle(arr, rng) {
        const out = arr.slice();
        for (let i = out.length - 1; i > 0; i--) {
          const j = Math.floor(rng() * (i + 1));
          const tmp = out[i]; out[i] = out[j]; out[j] = tmp;
        }
        return out;
      }

      // Smooth curated Southern Albanian & Standard progression for opening levels
      const CURATED_OPENERS = [
        "DRITA", "LULET", "ZEMRA", "BERAT", "DETAR",
        "KRIPA", "VALËT", "SOFRA", "SAZET", "GLIKO",
        "KALAJA", "VLORA", "KORÇA", "VJOSA", "TOMOR",
        "KËNGA", "VALLE", "BYREK", "IBRIK", "TEPSI",
        "BERATI", "KSAMIL", "PËRMET", "HIMARA", "LABËRI",
        "SOKAK", "KROJE", "JELEK", "QILIM", "SHAMI"
      ].filter(w => ALL_SEEDS.includes(w));

      const USED_CURATED = new Set(CURATED_OPENERS);
      const REST_5 = seededShuffle(ALL_SEEDS.filter(s => s.length === 5 && !USED_CURATED.has(s)), mulberry32(101));
      const REST_6 = seededShuffle(ALL_SEEDS.filter(s => s.length === 6 && !USED_CURATED.has(s)), mulberry32(202));
      const REST_7 = seededShuffle(ALL_SEEDS.filter(s => s.length === 7 && !USED_CURATED.has(s)), mulberry32(303));

      const MASTER_SEEDS = [...CURATED_OPENERS];
      const maxSeedBucket = Math.max(REST_5.length, REST_6.length, REST_7.length);
      for (let i = 0; i < maxSeedBucket; i++) {
        if (i < REST_5.length) MASTER_SEEDS.push(REST_5[i]);
        if (i < REST_6.length) MASTER_SEEDS.push(REST_6[i]);
        if (i < REST_7.length) MASTER_SEEDS.push(REST_7[i]);
      }

      // Hand-crafted Level 1 for instant warm familiarity
      const HANDCRAFTED = {
        1: {
          id: 1,
          letters: ["D", "R", "I", "T", "A"],
          rows: 4,
          cols: 7,
          words: [
            { word: "DRITA", r: 0, c: 2, dir: "H" },
            { word: "DITA", r: 0, c: 2, dir: "V" },
            { word: "ARTI", r: 3, c: 2, dir: "H" },
            { word: "ARI", r: 1, c: 0, dir: "H" },
            { word: "ART", r: 1, c: 0, dir: "V" }
          ],
          bonus: ["DAR", "RITA", "TIRA", "DITAR", "ATI", "TRI", "TRA", "RIT"]
        }
      };

      const LEVEL_CACHE = new Map();

      function buildCrossword(anchor, candidates, targetCount, rng) {
        const grid = new Map();
        const placed = [];
        const getCell = (r, c) => grid.get(`${r},${c}`);
        const setCell = (r, c, ch) => grid.set(`${r},${c}`, ch);

        function canPlace(word, r, c, dir) {
          const dr = dir === "V" ? 1 : 0, dc = dir === "H" ? 1 : 0;
          if (getCell(r - dr, c - dc) !== undefined) return -1;
          if (getCell(r + dr * word.length, c + dc * word.length) !== undefined) return -1;
          let crosses = 0;
          for (let i = 0; i < word.length; i++) {
            const cr = r + dr * i, cc = c + dc * i;
            const ex = getCell(cr, cc);
            if (ex !== undefined) {
              if (ex !== word[i]) return -1;
              crosses++;
            } else {
              if (dir === "H") {
                if (getCell(cr - 1, cc) !== undefined || getCell(cr + 1, cc) !== undefined) return -1;
              } else {
                if (getCell(cr, cc - 1) !== undefined || getCell(cr, cc + 1) !== undefined) return -1;
              }
            }
          }
          if (placed.length > 0 && crosses === 0) return -1;
          return crosses;
        }

        function placeWord(word, r, c, dir) {
          const dr = dir === "V" ? 1 : 0, dc = dir === "H" ? 1 : 0;
          for (let i = 0; i < word.length; i++) setCell(r + dr * i, c + dc * i, word[i]);
          placed.push({ word, r, c, dir });
        }

        placeWord(anchor, 0, 0, "H");

        for (const cand of candidates) {
          if (placed.length >= targetCount) break;
          if (cand === anchor || placed.some(p => p.word === cand)) continue;
          let best = null;
          for (const [key, ch] of grid.entries()) {
            const [er, ec] = key.split(",").map(Number);
            for (let i = 0; i < cand.length; i++) {
              if (cand[i] !== ch) continue;
              for (const dir of ["V", "H"]) {
                const r = dir === "V" ? er - i : er;
                const c = dir === "H" ? ec - i : ec;
                const crosses = canPlace(cand, r, c, dir);
                if (crosses > 0) {
                  let minR = r, maxR = dir === "V" ? r + cand.length - 1 : r;
                  let minC = c, maxC = dir === "H" ? c + cand.length - 1 : c;
                  for (const k of grid.keys()) {
                    const [kr, kc] = k.split(",").map(Number);
                    if (kr < minR) minR = kr; if (kr > maxR) maxR = kr;
                    if (kc < minC) minC = kc; if (kc > maxC) maxC = kc;
                  }
                  const h = maxR - minR + 1, w = maxC - minC + 1;
                  if (h > 8 || w > 8) continue;
                  const score = crosses * 20 - (h * w) - Math.abs(h - w) * 2 + rng() * 0.5;
                  if (!best || score > best.score) best = { r, c, dir, score };
                }
              }
            }
          }
          if (best) placeWord(cand, best.r, best.c, best.dir);
        }

        let minR = Infinity, maxR = -Infinity, minC = Infinity, maxC = -Infinity;
        for (const k of grid.keys()) {
          const [r, c] = k.split(",").map(Number);
          if (r < minR) minR = r; if (r > maxR) maxR = r;
          if (c < minC) minC = c; if (c > maxC) maxC = c;
        }
        return {
          rows: maxR - minR + 1,
          cols: maxC - minC + 1,
          words: placed.map(p => ({ word: p.word, r: p.r - minR, c: p.c - minC, dir: p.dir }))
        };
      }

      function getLevelById(levelId) {
        const id = Math.max(1, Math.floor(Number(levelId) || 1));
        if (LEVEL_CACHE.has(id)) return LEVEL_CACHE.get(id);

        const meta = getChapterMeta(id);
        let lvl;
        if (HANDCRAFTED[id]) {
          lvl = { ...HANDCRAFTED[id], ...meta };
        } else {
          const rng = mulberry32((id * 2654435761) ^ 0x9E3779B9);
          const anchor = MASTER_SEEDS[(id - 1) % MASTER_SEEDS.length];
          const wCnt = letterCounts(anchor);
          const formable = WORD_INDEX.filter(item => canForm(item.cnt, wCnt));
          // Prioritize Southern Albanian Folklore words + rich diverse word lengths
          const folkWords = seededShuffle(formable.filter(x => x.folk && x.w !== anchor).map(x => x.w), rng);
          const otherWords = seededShuffle(formable.filter(x => !x.folk && x.w !== anchor).map(x => x.w), rng);
          const candidates = [
            ...folkWords.sort((a, b) => b.length - a.length),
            ...otherWords.sort((a, b) => b.length - a.length)
          ];
          const targetCount = id <= 10 ? 5 : id <= 50 ? 6 : 7;
          const layout = buildCrossword(anchor, candidates, targetCount, rng);
          const placedSet = new Set(layout.words.map(w => w.word));
          const bonus = formable.map(x => x.w).filter(w => !placedSet.has(w));
          const letters = seededShuffle(Array.from(anchor), rng);
          lvl = {
            id,
            ...meta,
            letters,
            rows: layout.rows,
            cols: layout.cols,
            words: layout.words,
            bonus
          };
        }
        if (LEVEL_CACHE.size > 80) LEVEL_CACHE.clear();
        LEVEL_CACHE.set(id, lvl);
        return lvl;
      }

      /* =====================================================================
         3. SCENIC INLINE SVG BACKDROPS FOR SOUTHERN ALBANIA
      ===================================================================== */
      function getScenicSVG(theme) {
        const variant = ((theme - 1) % 5) + 1;
        if (variant === 1) {
          // Berat / Korça / Skrapar warm terracotta golden sunset
          return `<svg viewBox="0 0 600 900" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="g1" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="var(--bg-top)"/><stop offset="46%" stop-color="var(--bg-mid)"/><stop offset="78%" stop-color="#e39d5b"/><stop offset="100%" stop-color="var(--bg-bot)"/></linearGradient><radialGradient id="s1" cx="72%" cy="30%" r="36%"><stop offset="0%" stop-color="#fff4c4" stop-opacity="0.88"/><stop offset="50%" stop-color="#f59e0b" stop-opacity="0.32"/><stop offset="100%" stop-color="#f59e0b" stop-opacity="0"/></radialGradient></defs><rect width="600" height="900" fill="url(#g1)"/><rect width="600" height="900" fill="url(#s1)"/><circle cx="430" cy="265" r="54" fill="#fff3c4" opacity="0.7"/><path d="M0 535 Q145 430 305 480 T600 440 L600 900 L0 900 Z" fill="#6b3320" opacity="0.62"/><path d="M0 595 Q175 468 345 530 T600 500 L600 900 L0 900 Z" fill="#442014"/><path d="M125 505 L125 462 L145 462 L145 472 L160 472 L160 462 L180 462 L180 472 L195 472 L195 456 L225 456 L225 472 L245 472 L245 462 L270 462 L270 505 Z" fill="#32170e"/><g fill="#f5e6cf" opacity="0.22"><rect x="85" y="542" width="46" height="30" rx="2"/><rect x="142" y="536" width="52" height="34" rx="2"/><rect x="206" y="545" width="48" height="30" rx="2"/><rect x="112" y="582" width="54" height="32" rx="2"/><rect x="178" y="580" width="50" height="34" rx="2"/></g><path d="M55 660 Q64 585 73 660 Z M522 650 Q533 560 544 650 Z" fill="#1e0f09"/><path d="M0 685 Q240 645 430 695 T600 672 L600 900 L0 900 Z" fill="#1b0e09"/><path d="M355 725 Q465 710 600 735 L600 778 Q460 748 310 775 Z" fill="#e59a55" opacity="0.24"/></svg>`;
        }
        if (variant === 2) {
          // Ksamil / Himara / Syri i Kaltër Ionian turquoise sea & islets
          return `<svg viewBox="0 0 600 900" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="g2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="var(--bg-top)"/><stop offset="48%" stop-color="var(--bg-mid)"/><stop offset="74%" stop-color="#76c5c2"/><stop offset="100%" stop-color="var(--bg-bot)"/></linearGradient><radialGradient id="s2" cx="28%" cy="28%" r="36%"><stop offset="0%" stop-color="#fff9d6" stop-opacity="0.86"/><stop offset="50%" stop-color="#7dd3fc" stop-opacity="0.26"/><stop offset="100%" stop-color="#7dd3fc" stop-opacity="0"/></radialGradient></defs><rect width="600" height="900" fill="url(#g2)"/><rect width="600" height="900" fill="url(#s2)"/><circle cx="168" cy="250" r="46" fill="#fffbeb" opacity="0.72"/><path d="M0 540 Q180 485 360 520 T600 495 L600 900 L0 900 Z" fill="#13536b" opacity="0.6"/><rect x="0" y="555" width="600" height="345" fill="#0d4b63"/><ellipse cx="170" cy="600" rx="130" ry="12" fill="#99f6e4" opacity="0.24"/><ellipse cx="340" cy="645" rx="160" ry="14" fill="#bae6fd" opacity="0.16"/><path d="M75 590 Q150 532 235 590 Z" fill="#154d47"/><path d="M350 612 Q455 545 555 612 Z" fill="#11403b"/><path d="M0 715 Q260 675 600 735 L600 900 L0 900 Z" fill="#09222e"/></svg>`;
        }
        if (variant === 3) {
          // Gjirokastër / Vlorë stone castle & clock tower at sunset
          return `<svg viewBox="0 0 600 900" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="g3" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="var(--bg-top)"/><stop offset="46%" stop-color="var(--bg-mid)"/><stop offset="75%" stop-color="#dda071"/><stop offset="100%" stop-color="var(--bg-bot)"/></linearGradient></defs><rect width="600" height="900" fill="url(#g3)"/><circle cx="300" cy="285" r="52" fill="#fde68a" opacity="0.58"/><path d="M0 530 Q180 445 360 495 T600 465 L600 900 L0 900 Z" fill="#5e3136" opacity="0.72"/><path d="M210 510 L210 470 L395 470 L395 510 Z" fill="#321b22"/><rect x="345" y="432" width="24" height="42" fill="#2a151c"/><polygon points="341,432 357,414 373,432" fill="#2a151c"/><path d="M0 600 Q220 530 440 585 T600 560 L600 900 L0 900 Z" fill="#2c191f"/><path d="M0 715 Q280 675 600 725 L600 900 L0 900 Z" fill="#1a0f14"/></svg>`;
        }
        if (variant === 4) {
          // Vjosa Valley & Përmet emerald canyon & stone arched bridge
          return `<svg viewBox="0 0 600 900" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="g4" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="var(--bg-top)"/><stop offset="48%" stop-color="var(--bg-mid)"/><stop offset="76%" stop-color="#8ec7b0"/><stop offset="100%" stop-color="var(--bg-bot)"/></linearGradient></defs><rect width="600" height="900" fill="url(#g4)"/><circle cx="450" cy="220" r="42" fill="#fef9c3" opacity="0.68"/><path d="M0 545 L110 415 L220 490 L350 385 L490 485 L600 420 L600 900 L0 900 Z" fill="#1f4d45" opacity="0.82"/><path d="M0 615 Q210 555 410 600 T600 580 L600 900 L0 900 Z" fill="#14332d"/><path d="M190 610 Q300 545 410 610 L410 638 Q300 582 190 638 Z" fill="#0d211d"/><path d="M0 710 Q280 675 600 720 L600 900 L0 900 Z" fill="#0c1c19"/></svg>`;
        }
        // Korça / Pogradec warm lake dusk & mountain ridge
        return `<svg viewBox="0 0 600 900" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="g5" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="var(--bg-top)"/><stop offset="46%" stop-color="var(--bg-mid)"/><stop offset="75%" stop-color="#e0a46d"/><stop offset="100%" stop-color="var(--bg-bot)"/></linearGradient></defs><rect width="600" height="900" fill="url(#g5)"/><circle cx="300" cy="255" r="48" fill="#fef08a" opacity="0.65"/><path d="M0 540 Q180 455 340 490 T600 465 L600 900 L0 900 Z" fill="#3a2a38" opacity="0.72"/><rect x="0" y="585" width="600" height="315" fill="#1c1926"/><ellipse cx="300" cy="625" rx="145" ry="12" fill="#fde68a" opacity="0.22"/><path d="M0 715 Q290 680 600 725 L600 900 L0 900 Z" fill="#14111b"/></svg>`;
      }

      /* =====================================================================
         4. WEB AUDIO SYNTHESIZER
      ===================================================================== */
      const Sound = (() => {
        let ctx = null;
        const NOTES = [523.25, 587.33, 659.25, 783.99, 880.0, 1046.5, 1174.66];
        function ensure() {
          if (!state.soundOn) return null;
          if (!ctx) { const AC = window.AudioContext || window.webkitAudioContext; if (!AC) return null; ctx = new AC(); }
          if (ctx.state === "suspended") ctx.resume().catch(() => {});
          return ctx;
        }
        function tone(freq, dur = 0.11, type = "sine", gainVal = 0.12, delay = 0) {
          const ac = ensure(); if (!ac) return;
          const now = ac.currentTime + delay, osc = ac.createOscillator(), g = ac.createGain();
          osc.type = type; osc.frequency.setValueAtTime(freq, now);
          g.gain.setValueAtTime(0.0001, now); g.gain.exponentialRampToValueAtTime(gainVal, now + 0.014); g.gain.exponentialRampToValueAtTime(0.0001, now + dur);
          osc.connect(g); g.connect(ac.destination); osc.start(now); osc.stop(now + dur + 0.02);
        }
        return {
          select(s){ tone(NOTES[Math.min(s, NOTES.length - 1)], 0.11, "triangle", 0.12); },
          backtrack(){ tone(392, 0.09, "sine", 0.09); },
          undo(){ tone(440, 0.11, "sine", 0.11, 0); tone(330, 0.14, "sine", 0.1, 0.07); },
          shuffle(){ tone(493.88, 0.08, "triangle", 0.09, 0); tone(659.25, 0.09, "triangle", 0.09, 0.06); },
          hint(){ tone(783.99, 0.12, "sine", 0.11, 0); tone(1046.5, 0.18, "sine", 0.11, 0.08); },
          invalid(){ tone(210, 0.15, "sawtooth", 0.06, 0); tone(175, 0.16, "sawtooth", 0.05, 0.08); },
          duplicate(){ tone(523.25, 0.09, "sine", 0.09, 0); tone(523.25, 0.11, "sine", 0.08, 0.09); },
          wordFound(){ tone(523.25, 0.13, "triangle", 0.13, 0); tone(659.25, 0.13, "triangle", 0.13, 0.07); tone(783.99, 0.2, "triangle", 0.14, 0.14); },
          folkFound(){ tone(587.33, 0.12, "triangle", 0.13, 0); tone(739.99, 0.12, "triangle", 0.13, 0.07); tone(880, 0.22, "triangle", 0.14, 0.14); },
          bonusFound(){ tone(659.25, 0.12, "sine", 0.12, 0); tone(880.0, 0.18, "sine", 0.12, 0.08); },
          win(){ [523.25, 659.25, 783.99, 1046.5].forEach((f, i) => tone(f, 0.24, "triangle", 0.14, i * 0.09)); }
        };
      })();

      /* =====================================================================
         5. ACCOUNTS, AUTH GATE & PER-USER PROGRESS PERSISTENCE (ZERO COINS!)
      ===================================================================== */
      const ACCOUNTS_KEY = "fjalet_accounts_v2";
      const SESSION_KEY = "fjalet_session_v2";

      let authMode = "login"; // "login" | "register"
      let activeUser = null; // { username, displayName, isGuest }

      const state = {
        currentLevelId: 1,
        completedLevels: [],
        folkloreFound: [],
        soundOn: true,
        progress: {},
        wheelOrder: [],
        selectedSlots: [],
        selectionMode: null,
        activePointerId: null,
        pointerPos: null,
        dragMoved: false,
        dragStartPos: null,
        levelsPage: 1 // 5 chapters (50 levels) per page
      };

      function getAccounts() {
        try { return JSON.parse(localStorage.getItem(ACCOUNTS_KEY) || "{}") || {}; } catch (_) { return {}; }
      }
      function saveAccounts(accs) {
        try { localStorage.setItem(ACCOUNTS_KEY, JSON.stringify(accs)); } catch (_) {}
      }
      function simpleHash(str) {
        let h = 2166136261;
        for (let i = 0; i < str.length; i++) {
          h ^= str.charCodeAt(i);
          h = Math.imul(h, 16777619);
        }
        return (h >>> 0).toString(36);
      }

      function progressStorageKey() {
        const u = activeUser ? activeUser.username : "guest";
        return `fjalet_prog_v2_${u}`;
      }

      function loadUserProgress() {
        state.currentLevelId = 1;
        state.completedLevels = [];
        state.folkloreFound = [];
        state.progress = {};
        try {
          const raw = localStorage.getItem(progressStorageKey());
          if (!raw) return;
          const saved = JSON.parse(raw);
          if (saved && typeof saved === "object") {
            if (Number.isInteger(saved.currentLevelId) && saved.currentLevelId >= 1) state.currentLevelId = saved.currentLevelId;
            if (Array.isArray(saved.completedLevels)) state.completedLevels = saved.completedLevels.filter(Number.isInteger);
            if (Array.isArray(saved.folkloreFound)) state.folkloreFound = saved.folkloreFound;
            if (typeof saved.soundOn === "boolean") state.soundOn = saved.soundOn;
            if (saved.progress && typeof saved.progress === "object") state.progress = saved.progress;
          }
        } catch (_) {}
      }

      function saveUserProgress() {
        try {
          // Keep stored per-level progress tidy (latest 60 touched levels)
          const keys = Object.keys(state.progress);
          if (keys.length > 60) {
            keys.slice(0, keys.length - 60).forEach(k => {
              if (Number(k) !== state.currentLevelId) delete state.progress[k];
            });
          }
          localStorage.setItem(progressStorageKey(), JSON.stringify({
            currentLevelId: state.currentLevelId,
            completedLevels: state.completedLevels,
            folkloreFound: state.folkloreFound,
            soundOn: state.soundOn,
            progress: state.progress
          }));
        } catch (_) {}
      }

      function getCurrentLevel() {
        return getLevelById(state.currentLevelId);
      }

      function getLevelProg(id = state.currentLevelId) {
        if (!state.progress[id]) {
          state.progress[id] = { solvedWords: [], hintedCells: [], bonusFound: [], history: [] };
        }
        const p = state.progress[id];
        p.solvedWords ||= []; p.hintedCells ||= []; p.bonusFound ||= []; p.history ||= [];
        return p;
      }

      /* =====================================================================
         6. DOM REFERENCES
      ===================================================================== */
      const elAuthScreen = document.getElementById("authScreen");
      const elGameShell = document.getElementById("gameShell");
      const elTabLogin = document.getElementById("tabLogin");
      const elTabRegister = document.getElementById("tabRegister");
      const elAuthForm = document.getElementById("authForm");
      const elNameFieldGroup = document.getElementById("nameFieldGroup");
      const elAuthDisplayName = document.getElementById("authDisplayName");
      const elAuthUsername = document.getElementById("authUsername");
      const elAuthPassword = document.getElementById("authPassword");
      const elBtnTogglePwd = document.getElementById("btnTogglePwd");
      const elAuthRemember = document.getElementById("authRemember");
      const elAuthError = document.getElementById("authError");
      const elAuthSubmitBtn = document.getElementById("authSubmitBtn");
      const elBtnGuestLogin = document.getElementById("btnGuestLogin");

      const elScenicBg = document.getElementById("scenicBg");
      const elLevelBadgeText = document.getElementById("levelBadgeText");
      const elWonderTitle = document.getElementById("wonderTitle");
      const elChapterSub = document.getElementById("chapterSub");
      const elProfileInitial = document.getElementById("profileInitial");
      const elBoardStage = document.getElementById("boardStage");
      const elBoardGrid = document.getElementById("boardGrid");
      const elWordPreview = document.getElementById("wordPreview");
      const elBtnTapSubmit = document.getElementById("btnTapSubmit");
      const elToastPill = document.getElementById("toastPill");
      const elWheelWrap = document.getElementById("wheelWrap");
      const elWheelLines = document.getElementById("wheelLines");
      const elWheelPoly = document.getElementById("wheelPoly");
      const elWheelCenterBtn = document.getElementById("wheelCenterBtn");
      const elBtnUndo = document.getElementById("btnUndo");
      const elUndoBadge = document.getElementById("undoBadge");
      const elBtnBonus = document.getElementById("btnBonus");
      const elBonusBadge = document.getElementById("bonusBadge");
      const elBtnShuffle = document.getElementById("btnShuffle");
      const elBtnHint = document.getElementById("btnHint");
      const elBtnLevels = document.getElementById("btnLevels");
      const elBtnProfile = document.getElementById("btnProfile");
      const elBtnSound = document.getElementById("btnSound");
      const elIconSoundOn = document.getElementById("iconSoundOn");
      const elIconSoundOff = document.getElementById("iconSoundOff");
      const elBtnHelp = document.getElementById("btnHelp");

      const modalLevels = document.getElementById("modalLevels");
      const modalProfile = document.getElementById("modalProfile");
      const modalBonus = document.getElementById("modalBonus");
      const modalHelp = document.getElementById("modalHelp");
      const modalWin = document.getElementById("modalWin");
      const elLevelsList = document.getElementById("levelsList");
      const elBonusBody = document.getElementById("bonusBody");
      const elJumpInput = document.getElementById("jumpLevelInput");
      const elPageRangeLabel = document.getElementById("pageRangeLabel");
      const elBtnPrevPage = document.getElementById("btnPrevPage");
      const elBtnNextPage = document.getElementById("btnNextPage");

      let cellMap = new Map(), wheelNodeEls = [], toastTimer = null, previewResetTimer = null;

      /* =====================================================================
         7. AUTHENTICATION FLOW (LOGIN / REGISTER / GUEST / LOGOUT)
      ===================================================================== */
      function setAuthMode(mode) {
        authMode = mode;
        elTabLogin.classList.toggle("active", mode === "login");
        elTabLogin.setAttribute("aria-selected", String(mode === "login"));
        elTabRegister.classList.toggle("active", mode === "register");
        elTabRegister.setAttribute("aria-selected", String(mode === "register"));
        elNameFieldGroup.style.display = mode === "register" ? "flex" : "none";
        elAuthSubmitBtn.textContent = mode === "register" ? "Krijo Llogari & Luaj →" : "Hyr në Lojë →";
        elAuthPassword.setAttribute("autocomplete", mode === "register" ? "new-password" : "current-password");
        showAuthError("");
      }

      function showAuthError(msg) {
        elAuthError.textContent = msg;
        elAuthError.classList.toggle("show", Boolean(msg));
      }

      function enterGame(user, remember = true) {
        activeUser = user;
        if (remember && !user.isGuest) {
          try { localStorage.setItem(SESSION_KEY, JSON.stringify(user)); } catch (_) {}
        } else if (user.isGuest && remember) {
          try { sessionStorage.setItem(SESSION_KEY, JSON.stringify(user)); } catch (_) {}
        }
        loadUserProgress();
        const initial = (user.displayName || user.username || "M").trim().charAt(0).toUpperCase() || "M";
        elProfileInitial.textContent = initial;
        elAuthScreen.classList.add("hidden");
        elGameShell.setAttribute("aria-hidden", "false");
        loadLevel(state.currentLevelId, false);
        showToast(`Mirë se erdhe, ${user.displayName || user.username}!`, 2100);
      }

      function logoutToAuth() {
        closeModal(modalProfile);
        activeUser = null;
        try { localStorage.removeItem(SESSION_KEY); sessionStorage.removeItem(SESSION_KEY); } catch (_) {}
        elAuthPassword.value = "";
        showAuthError("");
        setAuthMode("login");
        elAuthScreen.classList.remove("hidden");
        elGameShell.setAttribute("aria-hidden", "true");
      }

      elTabLogin.addEventListener("click", () => setAuthMode("login"));
      elTabRegister.addEventListener("click", () => setAuthMode("register"));

      elBtnTogglePwd.addEventListener("click", () => {
        const isPwd = elAuthPassword.type === "password";
        elAuthPassword.type = isPwd ? "text" : "password";
        elBtnTogglePwd.textContent = isPwd ? "🙈" : "👁️";
      });

      elAuthForm.addEventListener("submit", (e) => {
        e.preventDefault();
        const rawUser = elAuthUsername.value.trim();
        const uname = rawUser.toLowerCase();
        const pwd = elAuthPassword.value;
        const remember = elAuthRemember.checked;

        if (uname.length < 2) {
          showAuthError("Shkruaj emrin e përdoruesit ose email-in (të paktën 2 karaktere).");
          return;
        }
        if (pwd.length < 4) {
          showAuthError("Fjalëkalimi duhet të ketë të paktën 4 karaktere.");
          return;
        }

        const accs = getAccounts();
        const hash = simpleHash(pwd);

        if (authMode === "register") {
          if (accs[uname]) {
            showAuthError("Ky emër përdoruesi ekziston tashmë. Kalo te 'Hyr' për t'u kyçur.");
            return;
          }
          const displayName = elAuthDisplayName.value.trim() || rawUser.split("@")[0];
          accs[uname] = { username: uname, displayName, hash, createdAt: Date.now() };
          saveAccounts(accs);
          enterGame({ username: uname, displayName, isGuest: false }, remember);
        } else {
          const existing = accs[uname];
          if (!existing) {
            // Friendly UX: if no account exists yet, automatically create it OR tell them?
            // Typical login: check account, offer instant register if not found
            showAuthError("Llogaria nuk u gjet. Prek 'Regjistrohu' sipër për ta krijuar brenda 2 sekondave!");
            return;
          }
          if (existing.hash !== hash) {
            showAuthError("Fjalëkalimi nuk është i saktë. Provo përsëri.");
            return;
          }
          enterGame({ username: existing.username, displayName: existing.displayName, isGuest: false }, remember);
        }
      });

      elBtnGuestLogin.addEventListener("click", () => {
        enterGame({ username: "mysafir", displayName: "Mysafir", isGuest: true }, true);
      });

      document.getElementById("btnLogout").addEventListener("click", logoutToAuth);

      /* =====================================================================
         8. TOAST, PREVIEW & CROSSWORD BOARD
      ===================================================================== */
      function showToast(msg, dur = 1950) {
        clearTimeout(toastTimer);
        elToastPill.textContent = msg;
        elToastPill.classList.add("show");
        toastTimer = setTimeout(() => elToastPill.classList.remove("show"), dur);
      }

      function updateWordPreview(fc = "") {
        clearTimeout(previewResetTimer);
        const w = getSelectedWord();
        elWordPreview.classList.remove("shake", "success", "bonus", "folk");
        if (w.length) {
          elWordPreview.textContent = w;
          elWordPreview.classList.add("visible");
          if (fc) elWordPreview.classList.add(fc);
        } else {
          elWordPreview.classList.remove("visible");
          elWordPreview.textContent = "";
        }
        elBtnTapSubmit.classList.toggle("show", state.selectionMode === "tap" && state.selectedSlots.length >= 2);
      }

      function flashWordPreview(w, sc) {
        clearTimeout(previewResetTimer);
        elWordPreview.textContent = w;
        elWordPreview.classList.remove("shake", "success", "bonus", "folk");
        elWordPreview.classList.add("visible");
        void elWordPreview.offsetWidth;
        if (sc) elWordPreview.classList.add(sc);
        elBtnTapSubmit.classList.remove("show");
        previewResetTimer = setTimeout(() => {
          elWordPreview.classList.remove("visible", "shake", "success", "bonus", "folk");
          elWordPreview.textContent = "";
        }, 500);
      }

      function buildCellMap(level) {
        const m = new Map();
        for (const w of level.words) {
          const chars = Array.from(w.word);
          for (let i = 0; i < chars.length; i++) {
            const r = w.dir === "V" ? w.r + i : w.r;
            const c = w.dir === "H" ? w.c + i : w.c;
            const k = `${r},${c}`;
            if (!m.has(k)) m.set(k, { r, c, letter: chars[i], words: [], el: null });
            m.get(k).words.push(w.word);
          }
        }
        return m;
      }

      function isCellRevealed(k, prog) {
        if (prog.hintedCells.includes(k)) return true;
        const cell = cellMap.get(k);
        return cell ? cell.words.some(w => prog.solvedWords.includes(w)) : false;
      }

      function isCellOnlyHinted(k, prog) {
        if (!prog.hintedCells.includes(k)) return false;
        const cell = cellMap.get(k);
        return cell ? !cell.words.some(w => prog.solvedWords.includes(w)) : false;
      }

      function computeTileSize() {
        const lvl = getCurrentLevel();
        const rect = elBoardStage.getBoundingClientRect();
        const aw = Math.max(240, rect.width - 24);
        const ah = Math.max(170, rect.height - 22);
        const gap = (lvl.rows >= 8 || lvl.cols >= 8) ? 4 : 5;
        const s = Math.max(28, Math.min(52, Math.floor((aw - (lvl.cols - 1) * gap) / lvl.cols), Math.floor((ah - (lvl.rows - 1) * gap) / lvl.rows)));
        document.documentElement.style.setProperty("--tile-size", `${s}px`);
        document.documentElement.style.setProperty("--tile-gap", `${gap}px`);
      }

      function renderBoard(animKeys = null, undoKeys = null) {
        const lvl = getCurrentLevel(), prog = getLevelProg(lvl.id);
        elBoardGrid.style.gridTemplateColumns = `repeat(${lvl.cols}, var(--tile-size))`;
        elBoardGrid.style.gridTemplateRows = `repeat(${lvl.rows}, var(--tile-size))`;
        elBoardGrid.innerHTML = "";
        for (let r = 0; r < lvl.rows; r++) {
          for (let c = 0; c < lvl.cols; c++) {
            const k = `${r},${c}`, cell = cellMap.get(k);
            if (!cell) {
              const sp = document.createElement("div");
              sp.className = "cell-spacer";
              elBoardGrid.appendChild(sp);
              continue;
            }
            const t = document.createElement("button");
            t.type = "button";
            t.className = "tile";
            t.dataset.key = k;
            if (isCellRevealed(k, prog)) {
              t.classList.add("revealed");
              if (isCellOnlyHinted(k, prog)) t.classList.add("hinted");
              t.textContent = cell.letter;
              t.setAttribute("aria-label", `Shkronja ${cell.letter}`);
              if (animKeys && animKeys.has(k)) t.classList.add("pop");
            } else {
              t.classList.add("hidden");
              t.setAttribute("aria-label", "Kuti e fshehur, prek për ta zbuluar falas");
              t.addEventListener("click", () => revealSpecificCell(k));
              if (undoKeys && undoKeys.has(k)) t.classList.add("undo-flash");
            }
            cell.el = t;
            elBoardGrid.appendChild(t);
          }
        }
        computeTileSize();
      }

      function pulseWordTiles(wordStr) {
        const w = getCurrentLevel().words.find(i => i.word === wordStr);
        if (!w) return;
        Array.from(w.word).forEach((_, i) => {
          const r = w.dir === "V" ? w.r + i : w.r, c = w.dir === "H" ? w.c + i : w.c;
          const cell = cellMap.get(`${r},${c}`);
          if (cell && cell.el) {
            cell.el.classList.remove("pulse-dup");
            void cell.el.offsetWidth;
            cell.el.classList.add("pulse-dup");
          }
        });
      }

      /* =====================================================================
         9. WHEEL INTERACTION (5, 6, OR 7 LETTERS — SWIPE + BACKTRACK + TAP)
      ===================================================================== */
      function getWheelGeometry() {
        const rect = elWheelWrap.getBoundingClientRect();
        const w = rect.width || 232, h = rect.height || 232;
        const count = state.wheelOrder.length || 5;
        const baseNode = parseFloat(getComputedStyle(document.documentElement).getPropertyValue("--node-size")) || 52;
        const nodeSize = count >= 7 ? Math.min(46, baseNode - 4) : baseNode;
        const radius = (w / 2) - (nodeSize / 2) - 9;
        return { rect, w, h, cx: w / 2, cy: h / 2, radius, nodeSize };
      }

      function getSlotPosition(slot, count, g) {
        const a = -Math.PI / 2 + (slot * 2 * Math.PI) / count;
        return { x: g.cx + g.radius * Math.cos(a), y: g.cy + g.radius * Math.sin(a) };
      }

      function renderWheelNodes() {
        const lvl = getCurrentLevel(), count = lvl.letters.length, g = getWheelGeometry();
        elWheelLines.setAttribute("viewBox", `0 0 ${g.w} ${g.h}`);
        wheelNodeEls.forEach(el => el.remove());
        wheelNodeEls = [];
        for (let slot = 0; slot < count; slot++) {
          const ch = lvl.letters[state.wheelOrder[slot]];
          const pos = getSlotPosition(slot, count, g);
          const b = document.createElement("div");
          b.className = count >= 7 ? "letter-node size-7" : "letter-node";
          b.dataset.slot = String(slot);
          b.textContent = ch;
          b.style.left = `${pos.x}px`;
          b.style.top = `${pos.y}px`;
          b.setAttribute("role", "button");
          b.setAttribute("aria-label", `Shkronja ${ch}`);
          elWheelWrap.appendChild(b);
          wheelNodeEls.push(b);
        }
        syncWheelVisuals();
      }

      function repositionWheelNodes() {
        const count = state.wheelOrder.length;
        if (!count || wheelNodeEls.length !== count) return;
        const g = getWheelGeometry();
        elWheelLines.setAttribute("viewBox", `0 0 ${g.w} ${g.h}`);
        wheelNodeEls.forEach((el, slot) => {
          const p = getSlotPosition(slot, count, g);
          el.style.left = `${p.x}px`;
          el.style.top = `${p.y}px`;
        });
        syncWheelVisuals();
      }

      function getSelectedWord() {
        const lvl = getCurrentLevel();
        return state.selectedSlots.map(s => lvl.letters[state.wheelOrder[s]]).join("");
      }

      function syncWheelVisuals() {
        const count = state.wheelOrder.length, g = getWheelGeometry();
        wheelNodeEls.forEach((el, s) => el.classList.toggle("selected", state.selectedSlots.includes(s)));
        const pts = state.selectedSlots.map(s => {
          const p = getSlotPosition(s, count, g);
          return `${p.x.toFixed(1)},${p.y.toFixed(1)}`;
        });
        if (state.selectionMode === "drag" && state.pointerPos && pts.length) {
          pts.push(`${state.pointerPos.x.toFixed(1)},${state.pointerPos.y.toFixed(1)}`);
        }
        elWheelPoly.setAttribute("points", pts.join(" "));
        updateActionBadges();
      }

      function hitTestSlot(cx, cy, scale = 0.62) {
        const g = getWheelGeometry(), x = cx - g.rect.left, y = cy - g.rect.top;
        const count = state.wheelOrder.length, th = g.nodeSize * scale;
        let best = -1, bd = Infinity;
        for (let s = 0; s < count; s++) {
          const p = getSlotPosition(s, count, g), d = Math.hypot(x - p.x, y - p.y);
          if (d <= th && d < bd) { best = s; bd = d; }
        }
        return { slot: best, x, y };
      }

      function clearSelection(rp = true) {
        state.selectedSlots = []; state.selectionMode = null; state.activePointerId = null;
        state.pointerPos = null; state.dragMoved = false; state.dragStartPos = null;
        syncWheelVisuals();
        if (rp) updateWordPreview();
      }

      elWheelWrap.addEventListener("pointerdown", e => {
        if (e.target.closest("#wheelCenterBtn")) return;
        const hit = hitTestSlot(e.clientX, e.clientY, 0.64);
        if (hit.slot === -1) { if (state.selectionMode === "tap" && state.selectedSlots.length) clearSelection(true); return; }
        e.preventDefault(); try { elWheelWrap.setPointerCapture(e.pointerId); } catch (_) {}
        state.activePointerId = e.pointerId; state.dragStartPos = { x: hit.x, y: hit.y }; state.pointerPos = { x: hit.x, y: hit.y }; state.dragMoved = false;
        if (state.selectionMode === "tap") {
          const idx = state.selectedSlots.indexOf(hit.slot);
          if (idx === -1) { state.selectedSlots.push(hit.slot); Sound.select(state.selectedSlots.length - 1); }
          else if (idx === state.selectedSlots.length - 1) {
            if (state.selectedSlots.length >= 3) { const w = getSelectedWord(); clearSelection(false); submitWord(w); return; }
            state.selectedSlots.pop(); Sound.backtrack(); if (!state.selectedSlots.length) state.selectionMode = null;
          }
          updateWordPreview(); syncWheelVisuals(); return;
        }
        state.selectedSlots = [hit.slot]; state.selectionMode = "drag"; Sound.select(0); updateWordPreview(); syncWheelVisuals();
      });

      elWheelWrap.addEventListener("pointermove", e => {
        if (state.activePointerId !== e.pointerId) return;
        e.preventDefault(); const hit = hitTestSlot(e.clientX, e.clientY, 0.56); state.pointerPos = { x: hit.x, y: hit.y };
        if (state.dragStartPos && Math.hypot(hit.x - state.dragStartPos.x, hit.y - state.dragStartPos.y) > 12) { state.dragMoved = true; state.selectionMode = "drag"; }
        if (hit.slot !== -1) {
          const len = state.selectedSlots.length, ex = state.selectedSlots.indexOf(hit.slot);
          if (ex === -1) { state.selectedSlots.push(hit.slot); state.dragMoved = true; state.selectionMode = "drag"; Sound.select(state.selectedSlots.length - 1); updateWordPreview(); }
          else if (len >= 2 && ex === len - 2) { state.selectedSlots.pop(); Sound.backtrack(); updateWordPreview(); }
        }
        syncWheelVisuals();
      });

      elWheelWrap.addEventListener("pointerup", e => {
        if (state.activePointerId !== e.pointerId) return;
        state.activePointerId = null; state.pointerPos = null;
        if (state.dragMoved || (state.selectedSlots.length >= 2 && state.selectionMode === "drag")) {
          const w = getSelectedWord(); clearSelection(false); if (w.length >= 2) submitWord(w); else updateWordPreview();
        } else { state.selectionMode = state.selectedSlots.length ? "tap" : null; updateWordPreview(); syncWheelVisuals(); }
      });

      elWheelWrap.addEventListener("pointercancel", () => clearSelection(true));
      elBtnTapSubmit.addEventListener("click", () => { const w = getSelectedWord(); if (w.length >= 2) { clearSelection(false); submitWord(w); } });
      elWheelCenterBtn.addEventListener("click", () => { if (state.selectionMode === "tap" && state.selectedSlots.length >= 2) { const w = getSelectedWord(); clearSelection(false); submitWord(w); } else shuffleWheel(); });

      /* =====================================================================
         10. GAMEPLAY: SUBMIT WORD, FREE UNDO, FREE HINT, SHUFFLE, FOLKLORE TAG
      ===================================================================== */
      function getWordKeys(w) {
        return Array.from(w.word).map((_, i) => `${w.dir === "V" ? w.r + i : w.r},${w.dir === "H" ? w.c + i : w.c}`);
      }

      function autoCompleteFullyHintedWords(lvl, prog, set) {
        const out = [];
        for (const w of lvl.words) {
          if (prog.solvedWords.includes(w.word)) continue;
          const ks = getWordKeys(w);
          if (ks.every(k => isCellRevealed(k, prog))) {
            prog.solvedWords.push(w.word); out.push(w.word); ks.forEach(k => set.add(k));
          }
        }
        return out;
      }

      function recordFolklore(word) {
        if (FOLK_BADGE_SET.has(word) && !state.folkloreFound.includes(word)) {
          state.folkloreFound.push(word);
        }
      }

      function submitWord(word) {
        const lvl = getCurrentLevel(), prog = getLevelProg(lvl.id);
        if (word.length < 3) { Sound.invalid(); flashWordPreview(word, "shake"); showToast("Fjala duhet të ketë të paktën 3 shkronja"); return; }

        const target = lvl.words.find(w => w.word === word);
        if (target) {
          if (prog.solvedWords.includes(word)) { Sound.duplicate(); flashWordPreview(word, ""); pulseWordTiles(word); showToast(`"${word}" është gjetur tashmë!`); return; }
          const ks = new Set(getWordKeys(target));
          prog.solvedWords.push(word);
          const extraAuto = autoCompleteFullyHintedWords(lvl, prog, ks);
          prog.history.push({ type: "word", word, extraSolved: extraAuto });
          const isFolk = FOLK_BADGE_SET.has(word);
          if (isFolk) {
            recordFolklore(word);
            Sound.folkFound();
            flashWordPreview(word, "folk");
            showToast(`🎶 Folklori i Jugut: ${word}!`);
          } else {
            Sound.wordFound();
            flashWordPreview(word, "success");
          }
          renderBoard(ks);
          updateActionBadges();
          saveUserProgress();
          checkLevelWin();
          return;
        }

        if (lvl.bonus && lvl.bonus.includes(word)) {
          if (prog.bonusFound.includes(word)) { Sound.duplicate(); flashWordPreview(word, "bonus"); showToast(`Fjala bonus "${word}" është ruajtur tashmë!`); return; }
          prog.bonusFound.push(word);
          prog.history.push({ type: "bonus", word });
          const isFolk = FOLK_BADGE_SET.has(word);
          if (isFolk) recordFolklore(word);
          Sound.bonusFound();
          flashWordPreview(word, "bonus");
          showToast(isFolk ? `🎶 Bonus i Jugut: ${word}!` : `⭐ Fjalë bonus e re: ${word}!`);
          updateActionBadges();
          saveUserProgress();
          return;
        }

        Sound.invalid();
        flashWordPreview(word, "shake");
      }

      // FREE UNDO ("Kthe mbrapsht" — ZERO coins, unlimited!)
      function undoLastMove() {
        if (state.selectedSlots.length > 0) {
          state.selectedSlots.pop();
          if (!state.selectedSlots.length) state.selectionMode = null;
          Sound.backtrack(); updateWordPreview(); syncWheelVisuals();
          return;
        }
        const lvl = getCurrentLevel(), prog = getLevelProg(lvl.id);
        if (!prog.history.length) { showToast("Nuk ka asnjë lëvizje për ta kthyer mbrapsht"); return; }
        const last = prog.history.pop(), aff = new Set();
        if (last.type === "word") {
          prog.solvedWords = prog.solvedWords.filter(w => w !== last.word && !(last.extraSolved || []).includes(w));
          const wo = lvl.words.find(w => w.word === last.word); if (wo) getWordKeys(wo).forEach(k => aff.add(k));
          (last.extraSolved || []).forEach(ew => { const eo = lvl.words.find(w => w.word === ew); if (eo) getWordKeys(eo).forEach(k => aff.add(k)); });
          showToast(`↩️ U kthye mbrapsht: ${last.word}`);
        } else if (last.type === "hint") {
          prog.hintedCells = prog.hintedCells.filter(k => k !== last.key);
          if (last.extraSolved && last.extraSolved.length) prog.solvedWords = prog.solvedWords.filter(w => !last.extraSolved.includes(w));
          aff.add(last.key);
          showToast("↩️ Ndihma u kthye mbrapsht");
        } else if (last.type === "bonus") {
          prog.bonusFound = prog.bonusFound.filter(w => w !== last.word);
          showToast(`↩️ U hoq fjala bonus: ${last.word}`);
        }
        Sound.undo(); renderBoard(null, aff); updateActionBadges(); saveUserProgress();
      }

      // FREE HINT (ZERO coins!)
      function revealSpecificCell(key) {
        const lvl = getCurrentLevel(), prog = getLevelProg(lvl.id);
        if (isCellRevealed(key, prog)) return;
        prog.hintedCells.push(key);
        const anim = new Set([key]), extraAuto = autoCompleteFullyHintedWords(lvl, prog, anim);
        prog.history.push({ type: "hint", key, extraSolved: extraAuto });
        const cell = cellMap.get(key);
        Sound.hint(); renderBoard(anim); updateActionBadges(); saveUserProgress();
        showToast(`💡 U zbulua shkronja "${cell ? cell.letter : ""}"`);
        checkLevelWin();
      }

      function useFreeHint() {
        const lvl = getCurrentLevel(), prog = getLevelProg(lvl.id);
        const hidden = [...cellMap.keys()].filter(k => !isCellRevealed(k, prog));
        if (!hidden.length) { showToast("Të gjitha shkronjat janë zbuluar!"); return; }
        const unsolved = lvl.words.filter(w => !prog.solvedWords.includes(w.word)).sort((a, b) => a.word.length - b.word.length);
        let chosen = hidden[0];
        for (const w of unsolved) { const f = getWordKeys(w).find(k => !isCellRevealed(k, prog)); if (f) { chosen = f; break; } }
        revealSpecificCell(chosen);
      }

      function shuffleWheel() {
        clearSelection(true);
        const arr = [...state.wheelOrder], before = arr.join(",");
        for (let a = 0; a < 6; a++) {
          for (let i = arr.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [arr[i], arr[j]] = [arr[j], arr[i]]; }
          if (arr.join(",") !== before) break;
        }
        state.wheelOrder = arr;
        Sound.shuffle();
        const lvl = getCurrentLevel();
        wheelNodeEls.forEach((el, s) => {
          const ch = lvl.letters[state.wheelOrder[s]];
          el.textContent = ch;
          el.setAttribute("aria-label", `Shkronja ${ch}`);
          el.style.transform = "translate(-50%,-50%) scale(.84)";
        });
        setTimeout(() => wheelNodeEls.forEach(el => { el.style.transform = ""; }), 120);
      }

      /* =====================================================================
         11. WIN MODAL, INFINITE LEVEL MAP, PROFILE & CONFETTI
      ===================================================================== */
      function checkLevelWin() {
        const lvl = getCurrentLevel(), prog = getLevelProg(lvl.id);
        if (!lvl.words.every(w => prog.solvedWords.includes(w.word))) return;
        if (!state.completedLevels.includes(lvl.id)) {
          state.completedLevels.push(lvl.id);
          saveUserProgress();
        }
        setTimeout(() => {
          Sound.win(); launchConfetti();
          document.getElementById("winEmoji").textContent = lvl.id % 10 === 0 ? "👑" : "🏆";
          document.getElementById("winTitle").textContent = `Bravo! Kalove Nivelin ${lvl.id}`;
          document.getElementById("winSub").textContent = `Zbulove të gjitha fjalët te ${lvl.name} (Kapitulli ${lvl.chapterNum})!`;
          document.getElementById("winWordsCount").textContent = `${lvl.words.length}/${lvl.words.length}`;
          document.getElementById("winBonusCount").textContent = String(prog.bonusFound.length);
          document.getElementById("btnNextLevel").textContent = `Niveli ${lvl.id + 1} →`;
          openModal(modalWin);
        }, 420);
      }

      function updateActionBadges() {
        const prog = getLevelProg();
        const uc = state.selectedSlots.length > 0 ? state.selectedSlots.length : prog.history.length;
        elUndoBadge.textContent = String(uc);
        elUndoBadge.classList.toggle("hidden", uc === 0);
        elBtnUndo.disabled = uc === 0;
        const bc = prog.bonusFound.length;
        elBonusBadge.textContent = String(bc);
        elBonusBadge.classList.toggle("hidden", bc === 0);
      }

      function renderHeader() {
        const lvl = getCurrentLevel();
        document.body.dataset.theme = String(lvl.theme);
        elScenicBg.innerHTML = getScenicSVG(lvl.theme);
        elLevelBadgeText.textContent = `Niv. ${lvl.id} / ∞`;
        elWonderTitle.textContent = lvl.name;
        elChapterSub.textContent = `Kapitulli ${lvl.chapterNum} • ${lvl.levelInChapter}/10`;
        elIconSoundOn.style.display = state.soundOn ? "" : "none";
        elIconSoundOff.style.display = state.soundOn ? "none" : "";
      }

      function loadLevel(id, reset = false) {
        const cleanId = Math.max(1, Math.min(999999, Math.floor(Number(id) || 1)));
        state.currentLevelId = cleanId;
        if (reset) state.progress[cleanId] = { solvedWords: [], hintedCells: [], bonusFound: [], history: [] };
        const lvl = getCurrentLevel();
        cellMap = buildCellMap(lvl);
        state.wheelOrder = lvl.letters.map((_, i) => i);
        clearSelection(true);
        renderHeader();
        renderBoard();
        renderWheelNodes();
        updateActionBadges();
        saveUserProgress();
      }

      function openModal(m) { m.classList.add("open"); }
      function closeModal(m) { m.classList.remove("open"); }

      function renderLevelsModal(page = state.levelsPage) {
        state.levelsPage = Math.max(1, page);
        const startChap = (state.levelsPage - 1) * 5 + 1; // 5 chapters = 50 levels per page
        const startLvl = (startChap - 1) * 10 + 1;
        const endLvl = startLvl + 49;
        elPageRangeLabel.textContent = `Nivelet ${startLvl} – ${endLvl}`;
        elBtnPrevPage.disabled = state.levelsPage <= 1;

        let html = "";
        for (let ch = startChap; ch < startChap + 5; ch++) {
          const w = SOUTHERN_WONDERS[(ch - 1) % SOUTHERN_WONDERS.length];
          const firstLvl = (ch - 1) * 10 + 1;
          let doneCount = 0;
          const pills = [];
          for (let offset = 0; offset < 10; offset++) {
            const lid = firstLvl + offset;
            const isCur = lid === state.currentLevelId;
            const isDone = state.completedLevels.includes(lid);
            if (isDone) doneCount++;
            const cls = isCur ? "level-pill current" : isDone ? "level-pill completed" : "level-pill";
            pills.push(`<button class="${cls}" type="button" data-pick-level="${lid}">${isDone && !isCur ? "✓" : lid}</button>`);
          }
          html += `
            <div class="chapter-card">
              <div class="chapter-card-head">
                <div>
                  <div class="chapter-name">Kap. ${ch} — ${w.name}</div>
                  <div class="chapter-sub">${w.subtitle}</div>
                </div>
                <div class="chapter-sub">${doneCount}/10</div>
              </div>
              <div class="level-pills">${pills.join("")}</div>
            </div>`;
        }
        elLevelsList.innerHTML = html;
        elLevelsList.querySelectorAll("[data-pick-level]").forEach(btn => {
          btn.addEventListener("click", () => {
            closeModal(modalLevels);
            loadLevel(Number(btn.dataset.pickLevel), false);
          });
        });
      }

      function renderProfileModal() {
        const name = activeUser ? (activeUser.displayName || activeUser.username) : "Mysafir";
        document.getElementById("profileAvatarBig").textContent = name.charAt(0).toUpperCase();
        document.getElementById("profileNameText").textContent = name;
        document.getElementById("profileSubText").textContent = activeUser && !activeUser.isGuest
          ? `@${activeUser.username} • Niveli aktual: ${state.currentLevelId}`
          : `Lojë si Mysafir • Niveli aktual: ${state.currentLevelId}`;
        document.getElementById("statCompleted").textContent = String(state.completedLevels.length);
        document.getElementById("statFolklore").textContent = String(state.folkloreFound.length);
      }

      function renderBonusModal() {
        const lvl = getCurrentLevel(), prog = getLevelProg(lvl.id);
        const total = Object.values(state.progress).reduce((a, p) => a + (p && p.bonusFound ? p.bonusFound.length : 0), 0);
        if (prog.bonusFound.length) {
          elBonusBody.innerHTML = `
            <p style="margin:0 0 6px;font-size:13px;color:#6b462c;font-weight:700;">Të gjetura në Nivelin ${lvl.id} (${prog.bonusFound.length}/${lvl.bonus.length}):</p>
            <div class="bonus-chips">${prog.bonusFound.map(w => `<span class="bonus-chip ${FOLK_SET.has(w) ? "folk-chip" : ""}">${FOLK_SET.has(w) ? "🎶 " : ""}${w}</span>`).join("")}</div>
            <p style="margin:0 0 14px;font-size:12.5px;color:#7c5236;font-weight:700;">Fjalë bonus të zbuluara gjithsej: ${total}</p>`;
        } else {
          elBonusBody.innerHTML = `
            <div class="bonus-empty">Nuk ke gjetur ende fjalë bonus në Nivelin ${lvl.id}.<br/>Formo fjalë shtesë shqipe (ose fjalë folklorike të Jugut!) që nuk janë në fjalëkryq.</div>
            <p style="margin:0 0 14px;font-size:12.5px;text-align:center;color:#7c5236;font-weight:700;">Fjalë bonus të mundshme: ${lvl.bonus.length} • Gjithsej të gjetura: ${total}</p>`;
        }
      }

      function launchConfetti() {
        const c = document.getElementById("confettiCanvas"), ctx = c.getContext("2d"); if (!ctx) return;
        const dpr = Math.min(window.devicePixelRatio || 1, 2);
        c.width = window.innerWidth * dpr; c.height = window.innerHeight * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
        const colors = ["#fbbf24", "#f97316", "#22c55e", "#38bdf8", "#f43f5e", "#fff7ed"];
        const pcs = Array.from({ length: 64 }, () => ({ x: window.innerWidth * (.2 + Math.random() * .6), y: window.innerHeight * .36, vx: (Math.random() - .5) * 9, vy: -Math.random() * 10 - 3, s: 5 + Math.random() * 6, r: Math.random() * 6.28, vr: (Math.random() - .5) * .25, col: colors[Math.floor(Math.random() * colors.length)], l: 1 }));
        let f = 0;
        (function tick() {
          ctx.clearRect(0, 0, window.innerWidth, window.innerHeight); let alive = false;
          for (const p of pcs) { p.x += p.vx; p.y += p.vy; p.vy += .26; p.r += p.vr; p.l -= .012; if (p.l > 0 && p.y < window.innerHeight + 30) { alive = true; ctx.save(); ctx.globalAlpha = Math.max(0, p.l); ctx.translate(p.x, p.y); ctx.rotate(p.r); ctx.fillStyle = p.col; ctx.fillRect(-p.s / 2, -p.s / 2, p.s, p.s * .65); ctx.restore(); } }
          if (alive && ++f < 110) requestAnimationFrame(tick); else ctx.clearRect(0, 0, window.innerWidth, window.innerHeight);
        })();
      }

      /* =====================================================================
         12. EVENT WIRING
      ===================================================================== */
      elBtnUndo.addEventListener("click", undoLastMove);
      elBtnShuffle.addEventListener("click", shuffleWheel);
      elBtnHint.addEventListener("click", useFreeHint);

      elBtnLevels.addEventListener("click", () => {
        state.levelsPage = Math.floor((state.currentLevelId - 1) / 50) + 1;
        renderLevelsModal(state.levelsPage);
        openModal(modalLevels);
      });
      elBtnPrevPage.addEventListener("click", () => renderLevelsModal(state.levelsPage - 1));
      elBtnNextPage.addEventListener("click", () => renderLevelsModal(state.levelsPage + 1));

      document.getElementById("btnJumpLevel").addEventListener("click", () => {
        const val = parseInt(elJumpInput.value, 10);
        if (!Number.isInteger(val) || val < 1) { showToast("Shkruaj një numër niveli (p.sh. 1000)"); return; }
        closeModal(modalLevels);
        elJumpInput.value = "";
        loadLevel(val, false);
        showToast(`🗺️ U hap Niveli ${val}!`);
      });

      document.querySelectorAll("[data-qjump]").forEach(btn => {
        btn.addEventListener("click", () => {
          const val = Number(btn.dataset.qjump);
          closeModal(modalLevels);
          loadLevel(val, false);
          showToast(`🗺️ U hap Niveli ${val}!`);
        });
      });

      elBtnProfile.addEventListener("click", () => { renderProfileModal(); openModal(modalProfile); });
      elBtnBonus.addEventListener("click", () => { renderBonusModal(); openModal(modalBonus); });
      elBtnHelp.addEventListener("click", () => openModal(modalHelp));
      elBtnSound.addEventListener("click", () => {
        state.soundOn = !state.soundOn; renderHeader(); saveUserProgress();
        showToast(state.soundOn ? "🔊 Zëri u aktivizua" : "🔇 Zëri u mbyll");
      });

      document.getElementById("btnNextLevel").addEventListener("click", () => {
        closeModal(modalWin);
        loadLevel(state.currentLevelId + 1, false);
      });
      document.getElementById("btnReplayLevel").addEventListener("click", () => {
        closeModal(modalWin);
        loadLevel(state.currentLevelId, true);
      });
      document.getElementById("btnShareWa").addEventListener("click", () => {
        const lvl = getCurrentLevel();
        const txt = `🇦🇱 Sapo kalova Nivelin ${lvl.id} (${lvl.name}) në "Fjalët e Mrekullive" — mbi 1,000 nivele shqip & folklor i Jugut, pa coins! Provo edhe ti: https://fjalet-e-mrekullive.vercel.app`;
        window.open(`https://wa.me/?text=${encodeURIComponent(txt)}`, "_blank", "noopener");
      });

      document.querySelectorAll("[data-close]").forEach(b => b.addEventListener("click", () => { const t = document.getElementById(b.dataset.close); if (t) closeModal(t); }));
      [modalLevels, modalProfile, modalBonus, modalHelp, modalWin].forEach(m => m.addEventListener("click", e => { if (e.target === m) closeModal(m); }));

      window.addEventListener("keydown", e => {
        if (!elAuthScreen.classList.contains("hidden")) return;
        if (document.querySelector(".modal-backdrop.open")) {
          if (e.key === "Escape") [modalLevels, modalProfile, modalBonus, modalHelp, modalWin].forEach(closeModal);
          return;
        }
        if (((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "z") || e.key === "Backspace") { e.preventDefault(); undoLastMove(); return; }
        if (e.key === "Enter" && state.selectedSlots.length >= 2) { e.preventDefault(); const w = getSelectedWord(); clearSelection(false); submitWord(w); return; }
        if (e.key === " ") { e.preventDefault(); shuffleWheel(); return; }
        const ch = e.key.toUpperCase();
        if (ch.length === 1 && /^[A-ZÇË]$/.test(ch)) {
          const lvl = getCurrentLevel();
          for (let s = 0; s < state.wheelOrder.length; s++) {
            if (!state.selectedSlots.includes(s) && lvl.letters[state.wheelOrder[s]] === ch) {
              state.selectedSlots.push(s); state.selectionMode = "tap";
              Sound.select(state.selectedSlots.length - 1); updateWordPreview(); syncWheelVisuals();
              break;
            }
          }
        }
      });

      window.addEventListener("resize", () => { computeTileSize(); repositionWheelNodes(); });
      if (typeof ResizeObserver !== "undefined") {
        const ro = new ResizeObserver(() => { computeTileSize(); repositionWheelNodes(); });
        ro.observe(elBoardStage); ro.observe(elWheelWrap);
      }

      /* =====================================================================
         13. BOOT — SHOW LOGIN GATE FIRST UNLESS USER ALREADY KEPT SIGNED IN
      ===================================================================== */
      elScenicBg.innerHTML = getScenicSVG(1);
      let existingSession = null;
      try {
        const raw = localStorage.getItem(SESSION_KEY) || sessionStorage.getItem(SESSION_KEY);
        if (raw) existingSession = JSON.parse(raw);
      } catch (_) {}

      if (existingSession && existingSession.username) {
        enterGame(existingSession, false);
      } else {
        // Render Level 1 silently behind the frosted Login Gate so transition is instant
        loadLevel(1, false);
        elAuthScreen.classList.remove("hidden");
        elGameShell.setAttribute("aria-hidden", "true");
      }
    })();
  </script>
</body>
</html>
"""

def build_html(include_manifest=True):
    manifest = '<link rel="manifest" href="manifest.webmanifest" />' if include_manifest else ""
    return (
        HTML_TEMPLATE
        .replace("__MANIFEST_LINK__", manifest)
        .replace("__DICT_WORDS__", DICT_WORDS_STR)
        .replace("__DICT_FOLKLORE__", DICT_FOLK_STR)
        .replace("__DICT_SEEDS__", DICT_SEEDS_STR)
    )

web_html = build_html(include_manifest=True)
with open("/home/antigravity/fjalet-e-mrekullive/index.html", "w", encoding="utf-8") as f:
    f.write(web_html)

print(f"Built /home/antigravity/fjalet-e-mrekullive/index.html ({len(web_html)//1024} KB)")
