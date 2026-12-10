<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Happy Birthday Shenbaga Devi ❤️</title>

<!-- Google Fonts: Romantic Script, Editorial Serif, Clean Sans & Tamil -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Great+Vibes&family=Noto+Sans+Tamil:wght@400;500;600;700&family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,500&family=Poppins:wght@300;400;500;600&display=swap" rel="stylesheet">

<style>
:root {
    --rose-deep: #5c1634;
    --rose-dark: #872b52;
    --rose-primary: #d9467f;
    --rose-soft: #f48fb1;
    --blush: #fff0f6;
    --gold: #e6b85c;
    --gold-light: #fae3b0;
    --cream: #fffaf2;
    --glass-bg: rgba(255, 255, 255, 0.72);
    --glass-border: rgba(255, 214, 230, 0.85);
    --shadow-soft: 0 18px 45px rgba(135, 43, 82, 0.14);
}

* {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}

html {
    scroll-behavior: smooth;
}

body {
    font-family: 'Poppins', 'Noto Sans Tamil', sans-serif;
    color: var(--rose-deep);
    background: radial-gradient(circle at top left, #fff5f8 0%, #ffe0ec 45%, #fdf2f8 100%);
    min-height: 100vh;
    overflow-x: hidden;
    line-height: 1.7;
}

.tamil-text {
    font-family: 'Noto Sans Tamil', 'Poppins', sans-serif;
}

.script-font {
    font-family: 'Great Vibes', cursive;
}

.serif-font {
    font-family: 'Playfair Display', Georgia, serif;
}

/* =========================================
   AMBIENT BACKGROUND CANVAS (Petals, Bokeh, Sparkles)
   ========================================= */
#ambientCanvas {
    position: fixed;
    inset: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
    z-index: 1;
}

#fxCanvas {
    position: fixed;
    inset: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
    z-index: 90;
}

/* =========================================
   CINEMATIC OPENING OVERLAY (Velvet & Gold)
   ========================================= */
#openingOverlay {
    position: fixed;
    inset: 0;
    z-index: 200;
    background: radial-gradient(ellipse at center, #3b0d22 0%, #1a0510 70%, #0d0208 100%);
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
    padding: 24px;
    color: var(--gold-light);
    transition: opacity 1.1s cubic-bezier(0.4, 0, 0.2, 1), transform 1.1s cubic-bezier(0.4, 0, 0.2, 1), visibility 1.1s;
    overflow: hidden;
}

#openingOverlay.opened {
    opacity: 0;
    transform: scale(1.08);
    visibility: hidden;
    pointer-events: none;
}

.stars-bg {
    position: absolute;
    inset: 0;
    background-image:
        radial-gradient(2px 2px at 15% 25%, #fff 70%, transparent),
        radial-gradient(2px 2px at 35% 75%, #fae3b0 70%, transparent),
        radial-gradient(1.5px 1.5px at 55% 15%, #fff 70%, transparent),
        radial-gradient(2px 2px at 78% 40%, #f48fb1 70%, transparent),
        radial-gradient(1.5px 1.5px at 85% 80%, #fff 70%, transparent),
        radial-gradient(2px 2px at 25% 60%, #fae3b0 70%, transparent),
        radial-gradient(1.5px 1.5px at 65% 65%, #fff 70%, transparent),
        radial-gradient(2px 2px at 45% 45%, #fae3b0 70%, transparent);
    animation: twinkle 4s infinite alternate ease-in-out;
    opacity: 0.75;
}

@keyframes twinkle {
    0% { opacity: 0.45; transform: scale(1); }
    100% { opacity: 0.95; transform: scale(1.02); }
}

.envelope-card {
    position: relative;
    z-index: 2;
    max-width: 520px;
    width: 100%;
    padding: 44px 28px;
    border-radius: 32px;
    background: linear-gradient(145deg, rgba(84, 18, 48, 0.78), rgba(40, 8, 22, 0.88));
    border: 1.5px solid rgba(230, 184, 92, 0.45);
    box-shadow: 0 25px 70px rgba(0, 0, 0, 0.65), inset 0 0 35px rgba(230, 184, 92, 0.12);
    backdrop-filter: blur(14px);
}

.envelope-badge {
    display: inline-block;
    padding: 6px 18px;
    border-radius: 999px;
    font-size: 12px;
    letter-spacing: 2.2px;
    text-transform: uppercase;
    color: var(--gold-light);
    border: 1px solid rgba(230, 184, 92, 0.45);
    background: rgba(230, 184, 92, 0.1);
    margin-bottom: 18px;
}

.envelope-title {
    font-family: 'Great Vibes', cursive;
    font-size: clamp(42px, 9vw, 64px);
    font-weight: 400;
    color: #fff;
    text-shadow: 0 0 24px rgba(244, 143, 177, 0.75);
    margin-bottom: 8px;
    line-height: 1.15;
}

.envelope-subtitle {
    font-family: 'Playfair Display', serif;
    font-size: clamp(16px, 3.5vw, 20px);
    color: var(--gold-light);
    margin-bottom: 28px;
    letter-spacing: 0.5px;
}

.open-heart-btn {
    position: relative;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 10px;
    padding: 16px 34px;
    border: 1.5px solid rgba(250, 227, 176, 0.7);
    border-radius: 999px;
    background: linear-gradient(135deg, #e75491 0%, #b52460 100%);
    color: #fff;
    font-family: 'Poppins', sans-serif;
    font-size: 16px;
    font-weight: 500;
    cursor: pointer;
    box-shadow: 0 0 0 0 rgba(231, 84, 145, 0.65), 0 12px 30px rgba(0, 0, 0, 0.45);
    animation: pulseGlow 2.1s infinite;
    transition: transform 0.25s ease, box-shadow 0.25s ease;
}

.open-heart-btn:hover {
    transform: translateY(-3px) scale(1.04);
}

@keyframes pulseGlow {
    0% { box-shadow: 0 0 0 0 rgba(231, 84, 145, 0.7), 0 12px 30px rgba(0,0,0,0.45); }
    70% { box-shadow: 0 0 0 22px rgba(231, 84, 145, 0), 0 12px 30px rgba(0,0,0,0.45); }
    100% { box-shadow: 0 0 0 0 rgba(231, 84, 145, 0), 0 12px 30px rgba(0,0,0,0.45); }
}

.envelope-hint {
    margin-top: 18px;
    font-size: 13px;
    color: rgba(255, 224, 236, 0.72);
}

/* =========================================
   MAIN CONTENT WRAPPER
   ========================================= */
main {
    position: relative;
    z-index: 2;
}

/* =========================================
   HERO HEADER
   ========================================= */
header.hero {
    min-height: 94vh;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
    padding: 56px 20px 44px;
    position: relative;
}

.hero-card {
    max-width: 780px;
    width: 100%;
    padding: 46px 28px;
    border-radius: 36px;
    background: linear-gradient(155deg, rgba(255, 255, 255, 0.8), rgba(255, 240, 246, 0.62));
    border: 1.5px solid rgba(255, 255, 255, 0.9);
    box-shadow: 0 24px 65px rgba(180, 56, 108, 0.16);
    backdrop-filter: blur(16px);
}

.lotus-motif {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 86px;
    height: 86px;
    border-radius: 50%;
    background: radial-gradient(circle, #fff 0%, #ffe3ef 70%, #ffd0e4 100%);
    box-shadow: 0 0 32px rgba(231, 84, 145, 0.35);
    margin-bottom: 18px;
    animation: floatSlow 3.4s ease-in-out infinite;
}

@keyframes floatSlow {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-9px); }
}

.hero h1 {
    font-family: 'Great Vibes', cursive;
    font-size: clamp(54px, 11vw, 94px);
    font-weight: 400;
    color: var(--rose-primary);
    line-height: 1.08;
    margin-bottom: 8px;
    text-shadow: 0 6px 24px rgba(217, 70, 127, 0.25);
}

.hero h2 {
    font-family: 'Playfair Display', serif;
    font-size: clamp(24px, 5vw, 38px);
    color: var(--rose-deep);
    font-weight: 600;
    margin-bottom: 12px;
}

.date-pill {
    display: inline-block;
    padding: 7px 22px;
    border-radius: 999px;
    background: linear-gradient(135deg, #fff7e6, #fae3b0);
    color: #8a5a0b;
    font-family: 'Playfair Display', serif;
    font-weight: 600;
    font-size: 16px;
    letter-spacing: 1px;
    border: 1px solid rgba(230, 184, 92, 0.65);
    box-shadow: 0 4px 14px rgba(230, 184, 92, 0.22);
    margin-bottom: 20px;
}

.hero-desc {
    font-size: clamp(15px, 3vw, 18px);
    color: var(--rose-dark);
    max-width: 540px;
    margin: 0 auto 10px;
}

.hero-from {
    font-family: 'Playfair Display', serif;
    font-style: italic;
    font-size: 19px;
    color: var(--rose-primary);
    margin-bottom: 26px;
}

/* =========================================
   BUTTONS & GLASS SECTIONS
   ========================================= */
.btn-romantic {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    border: none;
    padding: 13px 26px;
    margin: 6px;
    border-radius: 999px;
    color: #fff;
    background: linear-gradient(135deg, #ef6ca1 0%, #c83272 100%);
    font-family: 'Poppins', sans-serif;
    font-size: 15px;
    font-weight: 500;
    cursor: pointer;
    box-shadow: 0 10px 24px rgba(200, 50, 114, 0.28);
    transition: transform 0.25s ease, box-shadow 0.25s ease, filter 0.25s ease;
}

.btn-romantic:hover {
    transform: translateY(-3px) scale(1.03);
    box-shadow: 0 14px 28px rgba(200, 50, 114, 0.36);
    filter: brightness(1.04);
}

.btn-romantic:active {
    transform: translateY(0) scale(0.98);
}

.btn-gold {
    background: linear-gradient(135deg, #ecc26c 0%, #c98f2a 100%);
    box-shadow: 0 10px 24px rgba(201, 143, 42, 0.28);
}

.btn-whatsapp {
    background: linear-gradient(135deg, #25d366 0%, #128c7e 100%);
    box-shadow: 0 10px 24px rgba(18, 140, 126, 0.28);
}

.btn-outline {
    background: rgba(255, 255, 255, 0.85);
    color: var(--rose-primary);
    border: 1.5px solid #f1a8c6;
    box-shadow: 0 6px 16px rgba(135, 43, 82, 0.08);
}

section.glass-section {
    max-width: 960px;
    width: calc(100% - 28px);
    margin: 32px auto;
    padding: 42px 24px;
    border-radius: 32px;
    background: var(--glass-bg);
    border: 1.5px solid var(--glass-border);
    box-shadow: var(--shadow-soft);
    backdrop-filter: blur(14px);
    text-align: center;
    opacity: 0;
    transform: translateY(28px);
    transition: opacity 0.85s ease, transform 0.85s ease;
}

section.glass-section.visible {
    opacity: 1;
    transform: translateY(0);
}

.section-heading {
    font-family: 'Playfair Display', serif;
    font-size: clamp(26px, 5vw, 36px);
    color: var(--rose-primary);
    margin-bottom: 10px;
}

.section-sub {
    color: var(--rose-dark);
    font-size: 15.5px;
    max-width: 600px;
    margin: 0 auto 24px;
}

/* =========================================
   MUSIC CORNER
   ========================================= */
.music-box {
    max-width: 640px;
    margin: 0 auto;
    padding: 26px 22px;
    border-radius: 26px;
    background: linear-gradient(145deg, rgba(255, 245, 250, 0.92), rgba(255, 229, 241, 0.82));
    border: 1px solid rgba(244, 143, 177, 0.45);
    box-shadow: inset 0 0 24px rgba(255, 255, 255, 0.8);
}

.visualizer {
    display: flex;
    align-items: flex-end;
    justify-content: center;
    gap: 5px;
    height: 44px;
    margin: 14px auto 16px;
}

.vis-bar {
    width: 6px;
    height: 8px;
    border-radius: 999px;
    background: linear-gradient(to top, var(--rose-primary), var(--gold));
    transition: height 0.14s ease;
}

.lyrics-stage {
    min-height: 54px;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 10px 16px;
    margin: 12px 0 16px;
    border-radius: 16px;
    background: rgba(255, 255, 255, 0.78);
    border: 1px dashed rgba(217, 70, 127, 0.35);
    font-family: 'Playfair Display', serif;
    font-size: clamp(16px, 3.5vw, 20px);
    font-style: italic;
    color: var(--rose-primary);
    text-shadow: 0 0 14px rgba(217, 70, 127, 0.25);
}

.music-controls-row {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: center;
    gap: 10px;
    margin-top: 10px;
}

.volume-wrap {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: rgba(255, 255, 255, 0.8);
    padding: 8px 14px;
    border-radius: 999px;
    border: 1px solid #f1b6cf;
    font-size: 13px;
    color: var(--rose-dark);
}

input[type="range"] {
    accent-color: var(--rose-primary);
    cursor: pointer;
    width: 96px;
}

select, input[type="text"], textarea {
    width: 100%;
    max-width: 520px;
    padding: 13px 16px;
    border: 1.5px solid #ecc0d4;
    border-radius: 16px;
    background: rgba(255, 255, 255, 0.92);
    color: var(--rose-deep);
    font-family: inherit;
    font-size: 15px;
    outline: none;
    transition: border-color 0.25s, box-shadow 0.25s;
}

select:focus, input[type="text"]:focus, textarea:focus {
    border-color: var(--rose-primary);
    box-shadow: 0 0 0 4px rgba(217, 70, 127, 0.14);
}

textarea {
    min-height: 120px;
    resize: vertical;
}

.custom-mp3-wrap {
    margin-top: 14px;
    padding-top: 14px;
    border-top: 1px solid rgba(217, 70, 127, 0.15);
}

/* =========================================
   12 GLOSSY 3D BALLOONS
   ========================================= */
.balloons-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 22px 14px;
    max-width: 680px;
    margin: 28px auto 22px;
    padding: 10px 0;
}

.balloon-wrap {
    display: flex;
    flex-direction: column;
    align-items: center;
    cursor: pointer;
    user-select: none;
    animation: balloonFloat 3.2s ease-in-out infinite alternate;
    transition: transform 0.2s ease;
}

.balloon-wrap:hover {
    transform: scale(1.08);
}

.balloon-wrap:nth-child(2n) { animation-delay: 0.45s; }
.balloon-wrap:nth-child(3n) { animation-delay: 0.9s; }
.balloon-wrap:nth-child(4n) { animation-delay: 1.35s; }

@keyframes balloonFloat {
    0% { transform: translateY(0) rotate(-2deg); }
    100% { transform: translateY(-14px) rotate(2.5deg); }
}

.balloon-body {
    position: relative;
    width: 68px;
    height: 82px;
    border-radius: 50% 50% 48% 48% / 44% 44% 56% 56%;
    box-shadow: inset -10px -12px 20px rgba(0, 0, 0, 0.18), inset 8px 10px 18px rgba(255, 255, 255, 0.45), 0 12px 22px rgba(135, 43, 82, 0.22);
    display: flex;
    align-items: center;
    justify-content: center;
    color: rgba(255, 255, 255, 0.95);
    font-weight: 600;
    font-size: 18px;
    text-shadow: 0 2px 6px rgba(0, 0, 0, 0.2);
}

.balloon-body::before {
    content: '';
    position: absolute;
    top: 12px;
    left: 14px;
    width: 14px;
    height: 24px;
    border-radius: 50%;
    background: rgba(255, 255, 255, 0.45);
    transform: rotate(-22deg);
}

.balloon-body::after {
    content: '';
    position: absolute;
    bottom: -6px;
    left: 50%;
    transform: translateX(-50%);
    width: 10px;
    height: 8px;
    background: inherit;
    clip-path: polygon(50% 0%, 0% 100%, 100% 100%);
}

.balloon-string {
    width: 1.5px;
    height: 36px;
    background: linear-gradient(to bottom, rgba(160, 90, 120, 0.7), rgba(160, 90, 120, 0.15));
    margin-top: 4px;
}

.balloon-wrap.popped {
    animation: popOut 0.35s forwards ease-out;
    pointer-events: none;
}

@keyframes popOut {
    0% { transform: scale(1); opacity: 1; }
    50% { transform: scale(1.38); opacity: 0.7; }
    100% { transform: scale(0.2); opacity: 0; }
}

#balloonCount {
    font-weight: 500;
    color: var(--rose-primary);
    font-size: 16px;
    margin-top: 6px;
}

/* =========================================
   BALLOON POPUP MODAL
   ========================================= */
#complimentPopup {
    display: none;
    position: fixed;
    inset: 0;
    z-index: 150;
    background: rgba(45, 10, 26, 0.68);
    backdrop-filter: blur(8px);
    justify-content: center;
    align-items: center;
    padding: 20px;
}

.popup-card {
    width: 100%;
    max-width: 460px;
    background: linear-gradient(145deg, #ffffff 0%, #fff0f6 65%, #ffe3ef 100%);
    border: 1.5px solid rgba(255, 255, 255, 0.95);
    border-radius: 30px;
    padding: 36px 26px;
    text-align: center;
    box-shadow: 0 25px 75px rgba(0, 0, 0, 0.35);
    animation: modalPop 0.4s cubic-bezier(0.22, 1, 0.36, 1);
}

@keyframes modalPop {
    from { transform: scale(0.72) translateY(20px); opacity: 0; }
    to { transform: scale(1) translateY(0); opacity: 1; }
}

.popup-heart {
    font-size: 46px;
    animation: heartBeat 1.1s infinite;
    margin-bottom: 8px;
}

@keyframes heartBeat {
    0%, 100% { transform: scale(1); }
    45% { transform: scale(1.18); }
}

#popupEnglish {
    font-family: 'Playfair Display', serif;
    font-size: 22px;
    color: var(--rose-primary);
    margin: 12px 0 14px;
    line-height: 1.4;
}

#popupTamil {
    font-family: 'Noto Sans Tamil', sans-serif;
    font-size: 19px;
    font-weight: 500;
    color: var(--rose-deep);
    line-height: 1.7;
    margin-bottom: 18px;
    padding: 12px 14px;
    border-radius: 16px;
    background: rgba(255, 255, 255, 0.72);
}

/* =========================================
   INTERACTIVE SVG BIRTHDAY CAKE
   ========================================= */
.cake-stage {
    position: relative;
    display: flex;
    justify-content: center;
    align-items: center;
    min-height: 230px;
    margin: 10px auto 14px;
}

.cake-svg {
    width: 240px;
    max-width: 82vw;
    height: auto;
    filter: drop-shadow(0 16px 24px rgba(135, 43, 82, 0.18));
    transition: transform 0.45s ease;
}

.flame {
    transform-origin: center bottom;
    animation: flicker 0.65s infinite alternate ease-in-out;
    transition: opacity 0.4s ease;
}

.flame:nth-of-type(2) { animation-delay: 0.2s; }
.flame:nth-of-type(3) { animation-delay: 0.35s; }

@keyframes flicker {
    0% { transform: scale(1) rotate(-3deg); opacity: 0.95; }
    100% { transform: scale(1.12, 1.18) rotate(3deg); opacity: 1; }
}

.cake-blown .flame {
    opacity: 0;
    animation: none;
}

.smoke {
    opacity: 0;
    transition: opacity 0.4s ease;
}

.cake-blown .smoke {
    opacity: 0.85;
    animation: riseSmoke 2.2s ease-out forwards;
}

@keyframes riseSmoke {
    0% { transform: translateY(0) scale(0.8); opacity: 0.8; }
    100% { transform: translateY(-28px) scale(1.4); opacity: 0; }
}

#cakeSliceView {
    display: none;
    animation: modalPop 0.55s ease;
}

#cakeMessage {
    font-family: 'Playfair Display', serif;
    font-size: 19px;
    color: var(--rose-dark);
    margin-bottom: 18px;
}

/* =========================================
   WISHES CARD
   ========================================= */
.wishes-divider {
    width: 90px;
    height: 2px;
    background: linear-gradient(90deg, transparent, var(--gold), transparent);
    margin: 22px auto;
}

.wishes-text {
    font-size: 16.5px;
    color: var(--rose-deep);
    max-width: 650px;
    margin: 0 auto 10px;
}

.tamil-wish-title {
    font-family: 'Noto Sans Tamil', sans-serif;
    font-size: clamp(21px, 4.5vw, 27px);
    color: var(--rose-primary);
    margin: 14px 0 10px;
}

.tamil-wish-body {
    font-family: 'Noto Sans Tamil', sans-serif;
    font-size: 17px;
    color: var(--rose-deep);
    max-width: 640px;
    margin: 0 auto;
    line-height: 1.85;
}

/* =========================================
   POLAROID PHOTO GALLERY
   ========================================= */
.gallery-grid {
    display: flex;
    justify-content: center;
    flex-wrap: wrap;
    gap: 22px;
    margin-top: 26px;
}

.polaroid {
    position: relative;
    width: 215px;
    background: #fff;
    padding: 12px 12px 36px;
    border-radius: 8px;
    box-shadow: 0 14px 30px rgba(92, 22, 52, 0.16);
    transform: rotate(var(--rot, -2deg));
    transition: transform 0.3s ease, box-shadow 0.3s ease;
    cursor: pointer;
}

.polaroid:hover {
    transform: rotate(0deg) scale(1.06);
    box-shadow: 0 20px 42px rgba(92, 22, 52, 0.24);
    z-index: 4;
}

.polaroid img {
    width: 100%;
    height: 195px;
    object-fit: cover;
    border-radius: 4px;
    display: block;
}

.polaroid-caption {
    margin-top: 10px;
    font-family: 'Great Vibes', cursive;
    font-size: 22px;
    color: var(--rose-dark);
}

.polaroid-del {
    position: absolute;
    top: -9px;
    right: -9px;
    width: 28px;
    height: 28px;
    border-radius: 50%;
    border: none;
    background: var(--rose-primary);
    color: #fff;
    font-size: 14px;
    cursor: pointer;
    box-shadow: 0 4px 10px rgba(0, 0, 0, 0.2);
}

/* Lightbox */
#lightbox {
    display: none;
    position: fixed;
    inset: 0;
    z-index: 160;
    background: rgba(20, 4, 12, 0.86);
    backdrop-filter: blur(8px);
    justify-content: center;
    align-items: center;
    padding: 20px;
}

#lightbox img {
    max-width: 92vw;
    max-height: 84vh;
    border-radius: 16px;
    border: 4px solid #fff;
    box-shadow: 0 24px 65px rgba(0, 0, 0, 0.55);
}

/* =========================================
   PARCHMENT LOVE LETTER
   ========================================= */
.letter-paper {
    position: relative;
    max-width: 680px;
    margin: 0 auto;
    padding: 46px 32px 42px;
    border-radius: 20px;
    background: linear-gradient(180deg, #fffdf8 0%, #fff6e8 100%);
    border: 1.5px solid #ecd5b3;
    box-shadow: 0 18px 45px rgba(138, 90, 11, 0.12), inset 0 0 40px rgba(230, 184, 92, 0.14);
    text-align: left;
    color: #5b3042;
}

.wax-seal {
    position: absolute;
    top: -24px;
    left: 50%;
    transform: translateX(-50%);
    width: 54px;
    height: 54px;
    border-radius: 50%;
    background: radial-gradient(circle at 35% 35%, #e75491, #9e1b4d);
    color: #fae3b0;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 24px;
    box-shadow: 0 8px 18px rgba(158, 27, 77, 0.4);
    border: 2px solid rgba(250, 227, 176, 0.65);
}

.letter-paper p {
    font-family: 'Playfair Display', serif;
    font-size: 17.5px;
    line-height: 1.9;
    margin-bottom: 16px;
}

.letter-sign {
    text-align: right;
    margin-top: 24px;
}

.letter-sign .script-font {
    font-size: 40px;
    color: var(--rose-primary);
    line-height: 1.1;
}

/* =========================================
   SAVED REPLIES LIST
   ========================================= */
.saved-replies {
    max-width: 540px;
    margin: 20px auto 0;
    display: flex;
    flex-direction: column;
    gap: 12px;
    text-align: left;
}

.reply-item {
    padding: 14px 18px;
    border-radius: 16px;
    background: rgba(255, 255, 255, 0.85);
    border: 1px solid #f2bfd5;
    box-shadow: 0 6px 16px rgba(135, 43, 82, 0.08);
}

.reply-item-header {
    display: flex;
    justify-content: space-between;
    font-size: 13px;
    color: var(--rose-primary);
    font-weight: 600;
    margin-bottom: 4px;
}

/* =========================================
   TOAST MESSAGE BOX (No alert())
   ========================================= */
#toast {
    position: fixed;
    bottom: 24px;
    left: 50%;
    transform: translateX(-50%) translateY(90px);
    z-index: 250;
    background: linear-gradient(135deg, #5c1634, #9c2559);
    color: #fff;
    padding: 13px 24px;
    border-radius: 999px;
    font-size: 14.5px;
    box-shadow: 0 14px 35px rgba(0, 0, 0, 0.3);
    border: 1px solid rgba(250, 227, 176, 0.5);
    opacity: 0;
    transition: transform 0.35s ease, opacity 0.35s ease;
    pointer-events: none;
    text-align: center;
    max-width: 90vw;
}

#toast.show {
    transform: translateX(-50%) translateY(0);
    opacity: 1;
}

/* =========================================
   FOOTER
   ========================================= */
footer {
    text-align: center;
    padding: 44px 20px 60px;
    color: var(--rose-dark);
}

footer h2 {
    font-family: 'Great Vibes', cursive;
    font-size: 42px;
    color: var(--rose-primary);
    font-weight: 400;
    margin-bottom: 6px;
}

@media (max-width: 600px) {
    .balloons-grid {
        grid-template-columns: repeat(3, 1fr);
        gap: 18px 10px;
    }
    .balloon-body {
        width: 58px;
        height: 70px;
        font-size: 15px;
    }
    .letter-paper {
        padding: 40px 20px 30px;
    }
}
</style>
</head>

<body>

<!-- Ambient Falling Petals & Bokeh Canvas -->
<canvas id="ambientCanvas"></canvas>
<!-- Confetti, Sparkles & Fireworks Canvas -->
<canvas id="fxCanvas"></canvas>

<!-- =========================================
     CINEMATIC OPENING OVERLAY
     ========================================= -->
<div id="openingOverlay">
    <div class="stars-bg"></div>
    <div class="envelope-card">
        <div class="envelope-badge">✨ 25 December 2026 ✨</div>
        <h1 class="envelope-title">A Special Surprise</h1>
        <p class="envelope-subtitle">For My Dear Shenbaga Devi</p>
        <button class="open-heart-btn" onclick="openExperience()">
            Tap to Open Your World 💝
        </button>
        <p class="envelope-hint">Turn up your volume for a sweet birthday melody 🎵</p>
    </div>
</div>

<!-- =========================================
     MAIN BIRTHDAY EXPERIENCE
     ========================================= -->
<main>

    <!-- HERO HEADER -->
    <header class="hero">
        <div class="hero-card">
            <div class="lotus-motif" aria-hidden="true">
                <svg width="50" height="50" viewBox="0 0 64 64" fill="none">
                    <path d="M32 54C32 54 10 39.5 10 23.5C10 15.8 16 10 23 10C27.5 10 30.8 12.6 32 15.6C33.2 12.6 36.5 10 41 10C48 10 54 15.8 54 23.5C54 39.5 32 54 32 54Z" fill="url(#heartGrad)"/>
                    <defs>
                        <linearGradient id="heartGrad" x1="10" y1="10" x2="54" y2="54" gradientUnits="userSpaceOnUse">
                            <stop stop-color="#f48fb1"/>
                            <stop offset="1" stop-color="#c83272"/>
                        </linearGradient>
                    </defs>
                </svg>
            </div>

            <h1>Happy Birthday!</h1>
            <h2>My Dear Shenbaga Devi</h2>
            <div class="date-pill">25 December 2026</div>

            <p class="hero-desc">
                A little world of happiness, created especially for you.
            </p>
            <p class="hero-from">With love, Chandrakanth ❤️</p>

            <button class="btn-romantic" onclick="document.getElementById('balloonSection').scrollIntoView({behavior:'smooth'})">
                Open Your Birthday Surprise 💝
            </button>
        </div>
    </header>

    <!-- MUSIC CORNER -->
    <section id="musicSection" class="glass-section">
        <h2 class="section-heading">🎵 Your Special Music Corner</h2>
        <p class="section-sub">Every melody carries a little piece of my heart.</p>

        <div class="music-box">
            <select id="musicSelect" onchange="selectTrack()">
                <option value="happy-birthday">Happy Birthday Shenbaga Devi 🎂</option>
                <option value="tamil-melody">Tamil Melody Instrumental 🌸</option>
                <option value="tamil-romantic">Tamil Romantic Instrumental 💗</option>
                <option value="birthday-piano">Birthday Piano Melody ✨</option>
            </select>

            <div class="visualizer" id="visualizer" aria-hidden="true"></div>

            <div class="lyrics-stage" id="lyricsDisplay">
                🎵 Tap Play to hear your birthday melody...
            </div>

            <div class="music-controls-row">
                <button class="btn-romantic" id="playPauseBtn" onclick="toggleMusic()">
                    Play Music 🎶
                </button>
                <div class="volume-wrap">
                    <span>🔊</span>
                    <input type="range" id="volumeSlider" min="0" max="1" step="0.05" value="0.65" oninput="setVolume(this.value)">
                </div>
            </div>

            <div class="custom-mp3-wrap">
                <input type="file" id="customAudioFile" accept="audio/*" style="display:none" onchange="loadCustomAudio(event)">
                <button class="btn-romantic btn-outline" onclick="document.getElementById('customAudioFile').click()">
                    Load Your Own MP3 (Optional) 🎧
                </button>
                <audio id="customAudioPlayer" controls style="display:none; width:100%; margin-top:12px;"></audio>
            </div>
        </div>
    </section>

    <!-- 12 PERSONALIZED BALLOONS -->
    <section id="balloonSection" class="glass-section">
        <h2 class="section-heading">🎈 12 Little Reasons Why You're Special</h2>
        <p class="section-sub">Tap each balloon and discover a little message from me.</p>

        <div class="balloons-grid" id="balloonArea"></div>
        <p id="balloonCount">12 beautiful surprises waiting for you!</p>
    </section>

    <!-- INTERACTIVE BIRTHDAY CAKE -->
    <section id="cakeSection" class="glass-section">
        <h2 class="section-heading">🎂 Your Birthday Cake</h2>

        <div class="cake-stage">
            <!-- Multi-tier Rose & Gold SVG Cake -->
            <svg id="cakeSvg" class="cake-svg" viewBox="0 0 240 220" fill="none" xmlns="http://www.w3.org/2000/svg">
                <!-- Plate -->
                <ellipse cx="120" cy="196" rx="98" ry="16" fill="#f7dce8"/>
                <ellipse cx="120" cy="192" rx="88" ry="12" fill="#ffffff"/>

                <!-- Bottom Tier -->
                <rect x="44" y="132" width="152" height="58" rx="14" fill="url(#tierBottom)"/>
                <!-- Gold Ribbon -->
                <rect x="44" y="176" width="152" height="8" rx="4" fill="#e6b85c"/>
                <!-- Frosting Drips Bottom -->
                <path d="M44 142 Q56 156 68 142 Q80 158 92 142 Q104 156 116 142 Q128 158 140 142 Q152 156 164 142 Q176 158 196 142 L196 132 L44 132 Z" fill="#fff5f9"/>

                <!-- Top Tier -->
                <rect x="68" y="84" width="104" height="50" rx="12" fill="url(#tierTop)"/>
                <rect x="68" y="124" width="104" height="6" rx="3" fill="#e6b85c"/>
                <!-- Frosting Drips Top -->
                <path d="M68 94 Q80 106 92 94 Q104 108 116 94 Q128 106 140 94 Q152 108 172 94 L172 84 L68 84 Z" fill="#ffffff"/>

                <!-- Decorative Pearls -->
                <circle cx="84" cy="112" r="3" fill="#fae3b0"/>
                <circle cx="102" cy="112" r="3" fill="#fae3b0"/>
                <circle cx="120" cy="112" r="3" fill="#fae3b0"/>
                <circle cx="138" cy="112" r="3" fill="#fae3b0"/>
                <circle cx="156" cy="112" r="3" fill="#fae3b0"/>

                <!-- Candles -->
                <rect x="91" y="54" width="8" height="30" rx="3" fill="#fae3b0"/>
                <rect x="116" y="48" width="8" height="36" rx="3" fill="#f48fb1"/>
                <rect x="141" y="54" width="8" height="30" rx="3" fill="#fae3b0"/>

                <!-- Flames -->
                <path class="flame" d="M95 34 C99 42 101 47 95 52 C89 47 91 42 95 34 Z" fill="#ffb703"/>
                <path class="flame" d="M120 26 C125 35 127 41 120 46 C113 41 115 35 120 26 Z" fill="#ffb703"/>
                <path class="flame" d="M145 34 C149 42 151 47 145 52 C139 47 141 42 145 34 Z" fill="#ffb703"/>

                <!-- Rising Smoke Wisps (shown when blown) -->
                <path class="smoke" d="M95 48 Q91 38 97 30" stroke="#c8b6c0" stroke-width="2.5" stroke-linecap="round"/>
                <path class="smoke" d="M120 42 Q125 32 119 22" stroke="#c8b6c0" stroke-width="2.5" stroke-linecap="round"/>
                <path class="smoke" d="M145 48 Q141 38 147 30" stroke="#c8b6c0" stroke-width="2.5" stroke-linecap="round"/>

                <defs>
                    <linearGradient id="tierBottom" x1="44" y1="132" x2="196" y2="190" gradientUnits="userSpaceOnUse">
                        <stop stop-color="#f58bb4"/>
                        <stop offset="1" stop-color="#d4427c"/>
                    </linearGradient>
                    <linearGradient id="tierTop" x1="68" y1="84" x2="172" y2="134" gradientUnits="userSpaceOnUse">
                        <stop stop-color="#ffbad5"/>
                        <stop offset="1" stop-color="#e75491"/>
                    </linearGradient>
                </defs>
            </svg>

            <!-- Cake Slice Reveal -->
            <div id="cakeSliceView" style="font-size: 98px; line-height: 1;">🍰✨</div>
        </div>

        <p id="cakeMessage">Close your eyes and make a beautiful wish!</p>

        <div>
            <button class="btn-romantic btn-gold" onclick="blowCandles()">Blow Candles 🕯️</button>
            <button class="btn-romantic" onclick="cutCake()">Cut Your Cake 🔪</button>
        </div>
    </section>

    <!-- BIRTHDAY WISHES (ENGLISH & TAMIL) -->
    <section id="wishesSection" class="glass-section">
        <h2 class="section-heading">💌 My Birthday Wishes</h2>

        <p class="wishes-text">May your life be filled with endless happiness.</p>
        <p class="wishes-text">May your dreams become reality and your smile never disappear.</p>
        <p class="wishes-text">You deserve every beautiful thing this world has to offer.</p>

        <div class="wishes-divider"></div>

        <h3 class="tamil-wish-title">இனிய பிறந்தநாள் வாழ்த்துக்கள்! ❤️</h3>
        <p class="tamil-wish-body">
            உன் வாழ்க்கை முழுவதும் சந்தோஷமும், அன்பும், அழகான நினைவுகளும் நிறைந்திருக்கட்டும்.
        </p>
    </section>

    <!-- PHOTO MEMORIES GALLERY (Client-Side) -->
    <section id="photoSection" class="glass-section">
        <h2 class="section-heading">📸 Our Beautiful Memories</h2>
        <p class="section-sub">Add your favourite photographs — saved right here in your browser as polaroids.</p>

        <input type="file" id="photoInput" accept="image/png,image/jpeg,image/webp,image/gif" style="display:none" onchange="handlePhotoUpload(event)">
        <button class="btn-romantic" onclick="document.getElementById('photoInput').click()">
            Add Our Photograph 💗
        </button>

        <div class="gallery-grid" id="gallery"></div>
        <p id="photoStatus" style="margin-top:14px; font-size:14px; color:var(--rose-primary);"></p>
    </section>

    <!-- EMOTIONAL LOVE LETTER FROM CHANDRAKANTH -->
    <section id="letterSection" class="glass-section">
        <h2 class="section-heading">💗 A Letter From Chandrakanth</h2>
        <div style="height: 18px;"></div>

        <div class="letter-paper">
            <div class="wax-seal" aria-hidden="true">❤️</div>
            <p><strong>My Dear Shenbaga Devi,</strong></p>
            <p>
                On this beautiful day, I just want to remind you how special you are.
            </p>
            <p>
                Your smile makes ordinary moments beautiful. I wish you happiness, peace, success and countless reasons to smile.
            </p>
            <p>
                May this birthday become one of your sweetest memories.
            </p>

            <div class="letter-sign">
                <p style="margin-bottom:4px;">With all my love,</p>
                <div class="script-font">Chandrakanth ❤️</div>
            </div>
        </div>
    </section>

    <!-- YOUR REPLY SECTION -->
    <section id="replySection" class="glass-section">
        <h2 class="section-heading">💌 Your Reply</h2>
        <p class="section-sub">I am waiting to hear what you think!</p>

        <div style="display:flex; flex-direction:column; align-items:center; gap:12px;">
            <input type="text" id="replyName" value="Shenbaga Devi" placeholder="Your name">
            <textarea id="replyMessage" placeholder="Write something for me..."></textarea>
        </div>

        <div style="margin-top: 14px;">
            <button class="btn-romantic" onclick="saveReply()">Save Your Reply ❤️</button>
            <button class="btn-romantic btn-whatsapp" onclick="shareReply()">Share On WhatsApp 💚</button>
        </div>

        <p id="replyStatus" style="margin-top:12px; font-size:14.5px; color:var(--rose-primary); font-weight:500;"></p>
        <div class="saved-replies" id="savedRepliesList"></div>
    </section>

    <!-- FOOTER -->
    <footer>
        <h2>Made With Endless Love ❤️</h2>
        <p>From Chandrakanth to Shenbaga Devi</p>
        <p>25 December 2026 🌹</p>
    </footer>

</main>

<!-- BALLOON COMPLIMENT MODAL -->
<div id="complimentPopup" onclick="closePopup(event)">
    <div class="popup-card">
        <div class="popup-heart">💗</div>
        <h2 class="serif-font" style="color:var(--rose-dark); font-size:20px;">A Little Message For You</h2>
        <h3 id="popupEnglish"></h3>
        <p id="popupTamil"></p>
        <div style="font-size:28px; margin-bottom:14px;">🌹✨💕</div>
        <button class="btn-romantic" onclick="closePopup()">Close With Love ❤️</button>
    </div>
</div>

<!-- PHOTO LIGHTBOX -->
<div id="lightbox" onclick="this.style.display='none'">
    <img id="lightboxImg" src="" alt="Memory full view">
</div>

<!-- TOAST NOTIFICATION -->
<div id="toast"></div>

<script>
/* =========================================================
   TOAST HELPER (Replaces alert())
   ========================================================= */
let toastTimer;
function showToast(msg) {
    const toast = document.getElementById('toast');
    toast.textContent = msg;
    toast.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toast.classList.remove('show'), 3200);
}

/* =========================================================
   AMBIENT CANVAS (Falling Rose Petals + Bokeh)
   ========================================================= */
const ambientCanvas = document.getElementById('ambientCanvas');
const aCtx = ambientCanvas.getContext('2d');
const fxCanvas = document.getElementById('fxCanvas');
const fCtx = fxCanvas.getContext('2d');

let petals = [];
let particles = [];

function resizeCanvases() {
    ambientCanvas.width = window.innerWidth;
    ambientCanvas.height = window.innerHeight;
    fxCanvas.width = window.innerWidth;
    fxCanvas.height = window.innerHeight;
}
window.addEventListener('resize', resizeCanvases);
resizeCanvases();

function initPetals() {
    petals = [];
    const count = Math.min(34, Math.floor(window.innerWidth / 32));
    for (let i = 0; i < count; i++) {
        petals.push({
            x: Math.random() * ambientCanvas.width,
            y: Math.random() * ambientCanvas.height,
            size: 6 + Math.random() * 9,
            speedY: 0.45 + Math.random() * 0.85,
            speedX: -0.35 + Math.random() * 0.7,
            angle: Math.random() * Math.PI * 2,
            spin: -0.02 + Math.random() * 0.04,
            type: Math.random() > 0.35 ? 'petal' : 'bokeh',
            alpha: 0.25 + Math.random() * 0.45
        });
    }
}
initPetals();

function spawnBurst(x, y, count = 26, colors = ['#e75491', '#f48fb1', '#e6b85c', '#ffffff', '#ff9ebb']) {
    for (let i = 0; i < count; i++) {
        const angle = (Math.PI * 2 * i) / count + (Math.random() - 0.5) * 0.4;
        const speed = 2.2 + Math.random() * 5.2;
        particles.push({
            x, y,
            vx: Math.cos(angle) * speed,
            vy: Math.sin(angle) * speed - 1.5,
            size: 3 + Math.random() * 4.5,
            color: colors[Math.floor(Math.random() * colors.length)],
            life: 1,
            decay: 0.015 + Math.random() * 0.015,
            gravity: 0.08
        });
    }
}

function launchFireworks() {
    for (let i = 0; i < 5; i++) {
        setTimeout(() => {
            const x = window.innerWidth * (0.2 + Math.random() * 0.6);
            const y = window.innerHeight * (0.18 + Math.random() * 0.38);
            spawnBurst(x, y, 42, ['#e75491', '#e6b85c', '#fff0f6', '#ff6fa5', '#ffd166']);
        }, i * 320);
    }
}

// Interactive sparkle trail on click/touch
window.addEventListener('pointerdown', (e) => {
    spawnBurst(e.clientX, e.clientY, 10, ['#e6b85c', '#f48fb1', '#ffffff']);
});

function animateCanvases() {
    aCtx.clearRect(0, 0, ambientCanvas.width, ambientCanvas.height);
    for (const p of petals) {
        p.y += p.speedY;
        p.x += p.speedX + Math.sin(p.angle) * 0.3;
        p.angle += p.spin;

        if (p.y > ambientCanvas.height + 20) {
            p.y = -20;
            p.x = Math.random() * ambientCanvas.width;
        }
        if (p.x > ambientCanvas.width + 20) p.x = -20;
        if (p.x < -20) p.x = ambientCanvas.width + 20;

        aCtx.save();
        aCtx.translate(p.x, p.y);
        aCtx.rotate(p.angle);
        aCtx.globalAlpha = p.alpha;
        if (p.type === 'petal') {
            aCtx.fillStyle = '#f48fb1';
            aCtx.beginPath();
            aCtx.ellipse(0, 0, p.size, p.size * 0.55, 0, 0, Math.PI * 2);
            aCtx.fill();
        } else {
            const grad = aCtx.createRadialGradient(0, 0, 1, 0, 0, p.size * 1.4);
            grad.addColorStop(0, 'rgba(250, 227, 176, 0.9)');
            grad.addColorStop(1, 'rgba(250, 227, 176, 0)');
            aCtx.fillStyle = grad;
            aCtx.beginPath();
            aCtx.arc(0, 0, p.size * 1.4, 0, Math.PI * 2);
            aCtx.fill();
        }
        aCtx.restore();
    }

    fCtx.clearRect(0, 0, fxCanvas.width, fxCanvas.height);
    for (let i = particles.length - 1; i >= 0; i--) {
        const pt = particles[i];
        pt.x += pt.vx;
        pt.y += pt.vy;
        pt.vy += pt.gravity;
        pt.life -= pt.decay;
        if (pt.life <= 0) {
            particles.splice(i, 1);
            continue;
        }
        fCtx.save();
        fCtx.globalAlpha = pt.life;
        fCtx.fillStyle = pt.color;
        fCtx.beginPath();
        fCtx.arc(pt.x, pt.y, pt.size, 0, Math.PI * 2);
        fCtx.fill();
        fCtx.restore();
    }
    requestAnimationFrame(animateCanvases);
}

/* =========================================================
   CINEMATIC OPENING HANDLER
   ========================================================= */
function openExperience() {
    const overlay = document.getElementById('openingOverlay');
    overlay.classList.add('opened');
    spawnBurst(window.innerWidth / 2, window.innerHeight / 2, 55, ['#e6b85c', '#fae3b0', '#e75491', '#ffffff']);
    startSynthTrack('happy-birthday');
    showToast('Happy Birthday Shenbaga Devi! ❤️');
}

/* =========================================================
   SCROLL REVEAL FOR SECTIONS
   ========================================================= */
const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add('visible');
        }
    });
}, { threshold: 0.12 });

document.querySelectorAll('.glass-section').forEach(sec => observer.observe(sec));

/* =========================================================
   WEB AUDIO API POLYPHONIC SYNTHESIZER (4 TRACKS + LYRICS)
   ========================================================= */
let audioCtx = null;
let masterGain = null;
let isPlaying = false;
let currentTrackId = 'happy-birthday';
let stepIndex = 0;
let noteTimer = null;
let visTimer = null;

// Build Visualizer Bars
const visEl = document.getElementById('visualizer');
const visBars = [];
for (let i = 0; i < 18; i++) {
    const bar = document.createElement('div');
    bar.className = 'vis-bar';
    visEl.appendChild(bar);
    visBars.push(bar);
}

const NOTE_FREQ = {
    C4: 261.63, D4: 293.66, E4: 329.63, F4: 349.23, G4: 392.00, A4: 440.00, Bb4: 466.16, B4: 493.88,
    C5: 523.25, D5: 587.33, E5: 659.25, F5: 698.46, G5: 783.99, A5: 880.00,
    C3: 130.81, F3: 174.61, G3: 196.00, A3: 220.00, D3: 146.83
};

const TRACKS = {
    'happy-birthday': {
        tempo: 470,
        notes: [
            { n: 'C4', d: 0.75, c: 'C3', l: '🎵 Happy Birthday to you...' },
            { n: 'C4', d: 0.25, l: '🎵 Happy Birthday to you...' },
            { n: 'D4', d: 1, c: 'G3', l: '🎵 Happy Birthday to you...' },
            { n: 'C4', d: 1, l: '🎵 Happy Birthday to you...' },
            { n: 'F4', d: 1, c: 'F3', l: '🎵 Happy Birthday to you... 🎂' },
            { n: 'E4', d: 2, c: 'C3', l: '🎵 Happy Birthday to you... 🎂' },

            { n: 'C4', d: 0.75, c: 'C3', l: '💖 Happy Birthday to you...' },
            { n: 'C4', d: 0.25, l: '💖 Happy Birthday to you...' },
            { n: 'D4', d: 1, c: 'G3', l: '💖 Happy Birthday to you...' },
            { n: 'C4', d: 1, l: '💖 Happy Birthday to you...' },
            { n: 'G4', d: 1, c: 'G3', l: '💖 Happy Birthday to you... ✨' },
            { n: 'F4', d: 2, c: 'F3', l: '💖 Happy Birthday to you... ✨' },

            { n: 'C4', d: 0.75, c: 'C3', l: '🌸 Happy Birthday Dear Shenbaga Devi...' },
            { n: 'C4', d: 0.25, l: '🌸 Happy Birthday Dear Shenbaga Devi...' },
            { n: 'C5', d: 1, c: 'F3', l: '🌸 Happy Birthday Dear Shenbaga Devi...' },
            { n: 'A4', d: 1, l: '🌸 Happy Birthday Dear Shenbaga Devi...' },
            { n: 'F4', d: 1, c: 'F3', l: '🌸 Happy Birthday Dear Shenbaga Devi... ❤️' },
            { n: 'E4', d: 1, l: '🌸 Happy Birthday Dear Shenbaga Devi... ❤️' },
            { n: 'D4', d: 1.8, c: 'G3', l: '🌸 Happy Birthday Dear Shenbaga Devi... ❤️' },

            { n: 'Bb4', d: 0.75, c: 'F3', l: '🎂 Happy Birthday to you, my love! ❤️' },
            { n: 'Bb4', d: 0.25, l: '🎂 Happy Birthday to you, my love! ❤️' },
            { n: 'A4', d: 1, c: 'C3', l: '🎂 Happy Birthday to you, my love! ❤️' },
            { n: 'F4', d: 1, c: 'F3', l: '🎂 Happy Birthday to you, my love! ❤️' },
            { n: 'G4', d: 1, c: 'G3', l: '🎂 Happy Birthday to you, my love! ❤️' },
            { n: 'F4', d: 2.2, c: 'F3', l: '🎂 Happy Birthday Shenbaga Devi! ❤️' }
        ]
    },
    'tamil-melody': {
        tempo: 520,
        notes: [
            { n: 'E4', d: 1, c: 'C3', l: '🌸 Tamil Melody Instrumental — Gentle Breeze' },
            { n: 'G4', d: 1, l: '🌸 Tamil Melody Instrumental — Gentle Breeze' },
            { n: 'A4', d: 1.5, c: 'A3', l: '🌸 Every note whispers your name...' },
            { n: 'G4', d: 0.5, l: '🌸 Every note whispers your name...' },
            { n: 'E4', d: 1, c: 'F3', l: '🌸 Soft romantic pentatonic melody...' },
            { n: 'D4', d: 1, l: '🌸 Soft romantic pentatonic melody...' },
            { n: 'C4', d: 2, c: 'C3', l: '🌸 Created with love for Shenbaga Devi' },
            { n: 'D4', d: 1, c: 'G3', l: '🌸 May your smile shine forever ✨' },
            { n: 'E4', d: 1, l: '🌸 May your smile shine forever ✨' },
            { n: 'G4', d: 1.5, c: 'C3', l: '🌸 May your smile shine forever ✨' },
            { n: 'A4', d: 0.5, l: '🌸 May your smile shine forever ✨' },
            { n: 'C5', d: 2, c: 'F3', l: '🌸 Happy Birthday Shenbaga Devi ❤️' }
        ]
    },
    'tamil-romantic': {
        tempo: 560,
        notes: [
            { n: 'C4', d: 1, c: 'A3', l: '💗 Tamil Romantic Instrumental — Moonlight' },
            { n: 'E4', d: 1, l: '💗 Tamil Romantic Instrumental — Moonlight' },
            { n: 'A4', d: 1.5, c: 'F3', l: '💗 Your smile makes ordinary moments beautiful...' },
            { n: 'G4', d: 0.5, l: '💗 Your smile makes ordinary moments beautiful...' },
            { n: 'E4', d: 1.5, c: 'C3', l: '💗 Forever grateful for you...' },
            { n: 'D4', d: 1.5, c: 'G3', l: '💗 Forever grateful for you...' },
            { n: 'E4', d: 1, c: 'A3', l: '💗 With endless love from Chandrakanth ❤️' },
            { n: 'G4', d: 1, l: '💗 With endless love from Chandrakanth ❤️' },
            { n: 'A4', d: 2, c: 'F3', l: '💗 With endless love from Chandrakanth ❤️' }
        ]
    },
    'birthday-piano': {
        tempo: 480,
        notes: [
            { n: 'C5', d: 1, c: 'C3', l: '✨ Birthday Piano Melody — Dreamy Music Box' },
            { n: 'G4', d: 1, l: '✨ Birthday Piano Melody — Dreamy Music Box' },
            { n: 'E4', d: 1, c: 'F3', l: '✨ Close your eyes and make a wish...' },
            { n: 'G4', d: 1, l: '✨ Close your eyes and make a wish...' },
            { n: 'A4', d: 1.5, c: 'A3', l: '✨ Wishing you a lifetime of happiness...' },
            { n: 'G4', d: 0.5, l: '✨ Wishing you a lifetime of happiness...' },
            { n: 'F4', d: 1, c: 'F3', l: '✨ 25 December 2026 — Your Special Day 🎂' },
            { n: 'E4', d: 1, l: '✨ 25 December 2026 — Your Special Day 🎂' },
            { n: 'D4', d: 2, c: 'G3', l: '✨ 25 December 2026 — Your Special Day 🎂' }
        ]
    }
};

function ensureAudioCtx() {
    if (!audioCtx) {
        const AudioContextClass = window.AudioContext || window.webkitAudioContext;
        audioCtx = new AudioContextClass();
        masterGain = audioCtx.createGain();
        masterGain.gain.value = parseFloat(document.getElementById('volumeSlider').value);
        masterGain.connect(audioCtx.destination);
    }
    if (audioCtx.state === 'suspended') {
        audioCtx.resume();
    }
}

function playTone(freq, durationSec, type = 'triangle', vol = 0.25) {
    if (!audioCtx || !freq) return;
    const now = audioCtx.currentTime;
    const osc = audioCtx.createOscillator();
    const gain = audioCtx.createGain();
    osc.type = type;
    osc.frequency.setValueAtTime(freq, now);

    gain.gain.setValueAtTime(0.001, now);
    gain.gain.linearRampToValueAtTime(vol, now + 0.03);
    gain.gain.exponentialRampToValueAtTime(0.001, now + durationSec);

    osc.connect(gain);
    gain.connect(masterGain);
    osc.start(now);
    osc.stop(now + durationSec + 0.05);
}

function scheduleNextNote() {
    if (!isPlaying) return;
    const track = TRACKS[currentTrackId];
    const item = track.notes[stepIndex % track.notes.length];
    const durMs = item.d * track.tempo;
    const durSec = durMs / 1000;

    // Warm piano/music-box melody
    playTone(NOTE_FREQ[item.n], durSec * 1.15, 'triangle', 0.24);
    playTone(NOTE_FREQ[item.n] * 2, durSec * 0.6, 'sine', 0.06);

    // Soft warm pad chord
    if (item.c) {
        playTone(NOTE_FREQ[item.c], durSec * 2.2, 'sine', 0.12);
    }

    document.getElementById('lyricsDisplay').textContent = item.l;
    stepIndex = (stepIndex + 1) % track.notes.length;
    noteTimer = setTimeout(scheduleNextNote, durMs);
}

function startVisualizer() {
    clearInterval(visTimer);
    visTimer = setInterval(() => {
        visBars.forEach(bar => {
            const h = isPlaying ? (10 + Math.random() * 32) : 8;
            bar.style.height = h + 'px';
        });
    }, 140);
}

function startSynthTrack(trackId) {
    ensureAudioCtx();
    const customPlayer = document.getElementById('customAudioPlayer');
    if (!customPlayer.paused) customPlayer.pause();

    clearTimeout(noteTimer);
    currentTrackId = trackId;
    stepIndex = 0;
    isPlaying = true;
    document.getElementById('musicSelect').value = trackId;
    document.getElementById('playPauseBtn').textContent = 'Pause Music ⏸️';
    scheduleNextNote();
    startVisualizer();
}

function stopSynth() {
    isPlaying = false;
    clearTimeout(noteTimer);
    document.getElementById('playPauseBtn').textContent = 'Play Music 🎶';
    visBars.forEach(bar => bar.style.height = '8px');
}

function selectTrack() {
    const selected = document.getElementById('musicSelect').value;
    startSynthTrack(selected);
}

function toggleMusic() {
    if (isPlaying) {
        stopSynth();
    } else {
        startSynthTrack(document.getElementById('musicSelect').value);
    }
}

function setVolume(val) {
    if (masterGain) masterGain.gain.value = parseFloat(val);
    const customPlayer = document.getElementById('customAudioPlayer');
    if (customPlayer) customPlayer.volume = parseFloat(val);
}

function loadCustomAudio(event) {
    const file = event.target.files[0];
    if (!file) return;
    stopSynth();
    const url = URL.createObjectURL(file);
    const player = document.getElementById('customAudioPlayer');
    player.src = url;
    player.style.display = 'block';
    player.play().catch(() => {});
    document.getElementById('lyricsDisplay').textContent = '🎧 Playing your custom song: ' + file.name;
    showToast('Custom song loaded! 🎵');
}

/* =========================================================
   12 PERSONALIZED BALLOONS (Exact English + Tamil Messages)
   ========================================================= */
const compliments = [
    {
        english: "You're the most beautiful person in my world. ❤️",
        tamil: "என் உலகத்திலேயே மிகவும் அழகானவள் நீதான்."
    },
    {
        english: "Your smile makes my day brighter. 🌸",
        tamil: "உன் சிரிப்பு என் நாளையே அழகாக்குகிறது."
    },
    {
        english: "You're sweeter than all the chocolates. 🍫",
        tamil: "எல்லா இனிப்புகளையும் விட நீ மிகவும் இனிமையானவள்."
    },
    {
        english: "You deserve all the happiness in the world. 💗",
        tamil: "இந்த உலகத்தின் எல்லா சந்தோஷங்களுக்கும் நீ தகுதியானவள்."
    },
    {
        english: "Never stop smiling, my favourite person. 😊",
        tamil: "எப்போதும் இப்படியே சிரித்துக்கொண்டே இரு."
    },
    {
        english: "You make every moment special. ✨",
        tamil: "உன்னுடன் இருக்கும் ஒவ்வொரு நிமிடமும் சிறப்பானது."
    },
    {
        english: "You're my favourite reason to smile. 💕",
        tamil: "நான் சிரிப்பதற்கான அழகான காரணம் நீதான்."
    },
    {
        english: "Your happiness means everything. 🌹",
        tamil: "உன் சந்தோஷம்தான் எனக்கு எல்லாமே."
    },
    {
        english: "You're one of a kind. Never forget that. 💎",
        tamil: "உன்னைப் போல யாரும் இல்லை. அதை மறந்துவிடாதே."
    },
    {
        english: "May every dream of yours come true. 🌈",
        tamil: "உன் மனதில் இருக்கும் ஒவ்வொரு கனவும் நனவாகட்டும்."
    },
    {
        english: "You deserve endless love and care. 🥰",
        tamil: "உனக்கு அளவற்ற அன்பும் அக்கறையும் கிடைக்கட்டும்."
    },
    {
        english: "Happy birthday to my special girl! 🎂",
        tamil: "என் மனதிற்கு மிகவும் பிடித்தவளுக்கு இனிய பிறந்தநாள் வாழ்த்துகள்!"
    }
];

const balloonColors = [
    'linear-gradient(135deg, #ff7eb3, #d9467f)',
    'linear-gradient(135deg, #f6d365, #d49b38)',
    'linear-gradient(135deg, #ff9ebb, #e75491)',
    'linear-gradient(135deg, #d8b4fe, #a855f7)'
];

const balloonArea = document.getElementById('balloonArea');
let poppedCount = 0;

compliments.forEach((message, index) => {
    const wrap = document.createElement('div');
    wrap.className = 'balloon-wrap';
    wrap.setAttribute('role', 'button');
    wrap.setAttribute('tabindex', '0');
    wrap.setAttribute('aria-label', 'Open birthday message ' + (index + 1));

    const body = document.createElement('div');
    body.className = 'balloon-body';
    body.style.background = balloonColors[index % balloonColors.length];
    body.textContent = index + 1;

    const str = document.createElement('div');
    str.className = 'balloon-string';

    wrap.appendChild(body);
    wrap.appendChild(str);

    function popBalloon(e) {
        if (wrap.classList.contains('popped')) return;
        wrap.classList.add('popped');
        poppedCount++;

        const rect = wrap.getBoundingClientRect();
        spawnBurst(rect.left + rect.width / 2, rect.top + rect.height / 2, 28);

        document.getElementById('balloonCount').textContent =
            poppedCount === 12
                ? "You opened all 12 surprises! I love you! ❤️"
                : (12 - poppedCount) + " beautiful surprises remaining! 💗";

        document.getElementById('popupEnglish').textContent = message.english;
        document.getElementById('popupTamil').textContent = message.tamil;
        document.getElementById('complimentPopup').style.display = 'flex';

        if (poppedCount === 12) {
            launchFireworks();
        }
    }

    wrap.addEventListener('click', popBalloon);
    wrap.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' || e.key === ' ') {
            e.preventDefault();
            popBalloon(e);
        }
    });

    balloonArea.appendChild(wrap);
});

function closePopup(event) {
    if (event && event.target !== document.getElementById('complimentPopup')) return;
    document.getElementById('complimentPopup').style.display = 'none';
}

/* =========================================================
   INTERACTIVE BIRTHDAY CAKE
   ========================================================= */
function blowCandles() {
    const cakeSvg = document.getElementById('cakeSvg');
    const sliceView = document.getElementById('cakeSliceView');
    cakeSvg.style.display = 'block';
    sliceView.style.display = 'none';
    cakeSvg.classList.add('cake-blown');

    document.getElementById('cakeMessage').textContent =
        "Your wishes are travelling to the universe! 💗";

    const rect = cakeSvg.getBoundingClientRect();
    spawnBurst(rect.left + rect.width / 2, rect.top + 40, 32, ['#fae3b0', '#ffffff', '#e6b85c', '#f48fb1']);
}

function cutCake() {
    const cakeSvg = document.getElementById('cakeSvg');
    const sliceView = document.getElementById('cakeSliceView');
    cakeSvg.style.display = 'none';
    sliceView.style.display = 'block';

    document.getElementById('cakeMessage').textContent =
        "The sweetest birthday cake for the sweetest girl! ❤️";

    launchFireworks();
}

/* =========================================================
   CLIENT-SIDE POLAROID PHOTO GALLERY (FileReader + localStorage)
   ========================================================= */
const PHOTO_STORAGE_KEY = 'shenbaga_birthday_photos_v1';

function loadPhotos() {
    const gallery = document.getElementById('gallery');
    gallery.innerHTML = '';
    let photos = [];
    try {
        photos = JSON.parse(localStorage.getItem(PHOTO_STORAGE_KEY) || '[]');
    } catch (e) { photos = []; }

    photos.forEach((src, idx) => {
        const card = document.createElement('div');
        card.className = 'polaroid';
        card.style.setProperty('--rot', (idx % 2 === 0 ? -2.5 : 2.5) + 'deg');

        const img = document.createElement('img');
        img.src = src;
        img.alt = 'Birthday memory ' + (idx + 1);
        img.onclick = () => {
            document.getElementById('lightboxImg').src = src;
            document.getElementById('lightbox').style.display = 'flex';
        };

        const cap = document.createElement('div');
        cap.className = 'polaroid-caption';
        cap.textContent = 'Sweet Memory #' + (idx + 1);

        const del = document.createElement('button');
        del.className = 'polaroid-del';
        del.textContent = '×';
        del.title = 'Remove photo';
        del.onclick = (e) => {
            e.stopPropagation();
            photos.splice(idx, 1);
            localStorage.setItem(PHOTO_STORAGE_KEY, JSON.stringify(photos));
            loadPhotos();
            showToast('Photo removed');
        };

        card.appendChild(img);
        card.appendChild(cap);
        card.appendChild(del);
        gallery.appendChild(card);
    });
}

function handlePhotoUpload(event) {
    const file = event.target.files[0];
    const status = document.getElementById('photoStatus');
    if (!file) return;

    const reader = new FileReader();
    reader.onload = function(e) {
        try {
            const photos = JSON.parse(localStorage.getItem(PHOTO_STORAGE_KEY) || '[]');
            photos.push(e.target.result);
            localStorage.setItem(PHOTO_STORAGE_KEY, JSON.stringify(photos));
            loadPhotos();
            status.textContent = 'Your photograph has been added! ❤️';
            showToast('Memory added to your polaroid wall! 📸');
        } catch (err) {
            status.textContent = 'Photo is a bit too large for browser storage — try a smaller image.';
        }
    };
    reader.readAsDataURL(file);
}

/* =========================================================
   CLIENT-SIDE REPLY SAVING + WHATSAPP SHARE
   ========================================================= */
const REPLY_STORAGE_KEY = 'shenbaga_birthday_replies_v1';

function renderReplies() {
    const container = document.getElementById('savedRepliesList');
    container.innerHTML = '';
    let replies = [];
    try {
        replies = JSON.parse(localStorage.getItem(REPLY_STORAGE_KEY) || '[]');
    } catch (e) { replies = []; }

    replies.forEach(item => {
        const div = document.createElement('div');
        div.className = 'reply-item';
        div.innerHTML = `
            <div class="reply-item-header">
                <span>💗 ${escapeHtml(item.name)}</span>
                <span>${escapeHtml(item.time)}</span>
            </div>
            <div>${escapeHtml(item.message)}</div>
        `;
        container.appendChild(div);
    });
}

function escapeHtml(str) {
    return String(str).replace(/[&<>"']/g, s => ({
        '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
    }[s]));
}

function saveReply() {
    const name = document.getElementById('replyName').value.trim() || 'Shenbaga Devi';
    const message = document.getElementById('replyMessage').value.trim();
    const status = document.getElementById('replyStatus');

    if (!message) {
        status.textContent = 'Please write your reply first.';
        showToast('Please write a sweet message first 💌');
        return;
    }

    try {
        const replies = JSON.parse(localStorage.getItem(REPLY_STORAGE_KEY) || '[]');
        replies.unshift({
            name,
            message,
            time: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
        });
        localStorage.setItem(REPLY_STORAGE_KEY, JSON.stringify(replies));
        document.getElementById('replyMessage').value = '';
        status.textContent = 'Your reply has been saved! ❤️';
        renderReplies();
        showToast('Reply saved with love! ❤️');
    } catch (e) {
        status.textContent = 'Could not save reply in browser storage.';
    }
}

function shareReply() {
    const name = document.getElementById('replyName').value.trim() || 'Shenbaga Devi';
    const message = document.getElementById('replyMessage').value.trim();

    if (!message) {
        showToast('Please write your reply first 💌');
        return;
    }

    const text = `Birthday reply from ${name}:\n${message}`;
    const url = 'https://wa.me/?text=' + encodeURIComponent(text);
    window.open(url, '_blank');
}

/* =========================================================
   INIT ON WINDOW LOAD
   ========================================================= */
window.onload = function() {
    animateCanvases();
    loadPhotos();
    renderReplies();
};
</script>
</body>
</html>
