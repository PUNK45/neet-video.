#!/usr/bin/env python3
# ======================================================
# NOVA — NEET 550+ MOTIVATIONAL VIDEO GENERATOR
# Vertical 1080 x 1920 MP4 (Ready for Google Colab)
# ======================================================

import os
import sys
import math
import json
import base64
import asyncio
import subprocess

FPS = 24
SR = 24000
OUTPUT_VIDEO = "nova_neet_550.mp4"

SCENES = [
    ["intro", "HEY, FUTURE DOCTOR!",
     "Hey, future doctor! Are you dreaming of scoring five hundred and fifty plus in NEET?"],
    ["intro", "YOU CAN START TODAY",
     "It is possible. Your starting point, available time and consistency will determine your progress."],
    ["score", "YOUR TARGET SCORE",
     "Let's break down your target into three simple goals."],
    ["score", "BIOLOGY • 330",
     "Three hundred and thirty marks in Biology."],
    ["score", "CHEMISTRY • 130",
     "One hundred and thirty marks in Chemistry."],
    ["score", "PHYSICS • 100",
     "And one hundred marks in Physics. That's a total of five hundred and sixty marks!"],
    ["bio", "MASTER BIOLOGY",
     "Make N C E R T your best friend. Read every line carefully."],
    ["bio", "PRACTISE EVERY DAY",
     "Revise diagrams and tables. Build towards one hundred to one hundred and fifty questions daily."],
    ["chem", "MASTER CHEMISTRY",
     "For inorganic chemistry, focus on N C E R T. For organic chemistry, understand reaction mechanisms."],
    ["chem", "PRACTISE NUMERICALS",
     "For physical chemistry, revise formulas and practise numerical problems every day."],
    ["physics", "CONQUER PHYSICS",
     "Don't be afraid of Physics! Start with modern physics, semiconductors and current electricity."],
    ["physics", "BUILD YOUR CONFIDENCE",
     "Continue with electrostatics, ray optics and other manageable chapters. Solve previous years' questions."],
    ["time", "YOUR DAILY ROUTINE",
     "If you're preparing full time, gradually build towards this study schedule."],
    ["time", "FOCUSED STUDY",
     "Three hours of Biology. Three hours of Physics. And two and a half hours of Chemistry."],
    ["time", "REVISION MATTERS",
     "One hour of revision, and one hour of test analysis. Remember to get seven to eight hours of sleep."],
    ["motivate", "CONSISTENCY WINS",
     "Stop comparing yourself with others. Stop regretting yesterday. Start working today."],
    ["motivate", "PROGRESS OVER PERFECTION",
     "You don't need to be perfect. You need to be consistent."],
    ["end", "550+ NEET",
     "Your dream of wearing that white coat is worth fighting for."],
    ["end", "START TODAY",
     "Now open your N C E R T, and let's get to work, future doctor!"]
]


def setup_dependencies():
    print("📦 Installing dependencies (takes ~30-60s on first run)...")
    subprocess.run(
        [sys.executable, "-m", "pip", "install", "-q",
         "edge-tts", "playwright", "numpy", "scipy", "requests"],
        check=True,
    )
    res = subprocess.run(
        [sys.executable, "-m", "playwright", "install", "--with-deps", "chromium"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    if res.returncode != 0:
        raise RuntimeError(f"Playwright Chromium install failed:\n{res.stderr}")

    subprocess.run(
        "sudo apt-get -qq update && sudo apt-get -qq install -y "
        "ffmpeg espeak-ng fonts-liberation fonts-dejavu-core >/dev/null 2>&1",
        shell=True,
        check=True,
    )


HTML_BODY = r"""
const scenes = __SCENES__;
const mouthData = __MOUTH__;
const FPS = __FPS__;

const out = document.getElementById('out');
const ctx = out.getContext('2d');

const renderer = new THREE.WebGLRenderer({
    antialias: true, alpha: true, preserveDrawingBuffer: true
});
renderer.setSize(1080, 1920);
renderer.setClearColor(0x000000, 0);
renderer.outputColorSpace = THREE.SRGBColorSpace;

const world = new THREE.Scene();
const camera = new THREE.OrthographicCamera(-270, 270, 480, -480, 1, 2500);
camera.position.z = 1000;

world.add(new THREE.HemisphereLight(0xdaf8ff, 0x173968, 2.4));

const key = new THREE.DirectionalLight(0xffffff, 3.2);
key.position.set(-350, 550, 600);
world.add(key);

const rim = new THREE.DirectionalLight(0x00ddff, 3.5);
rim.position.set(400, 200, -300);
world.add(rim);

const glow = new THREE.PointLight(0x00ccff, 28000, 700);
glow.position.set(-200, 100, 250);
world.add(glow);

const white = new THREE.MeshPhongMaterial({ color: 0xeffaff, specular: 0xffffff, shininess: 100 });
const dark  = new THREE.MeshPhongMaterial({ color: 0x07172e, specular: 0x335477, shininess: 90 });
const steel = new THREE.MeshPhongMaterial({ color: 0x587b9e, shininess: 120 });
const cyan  = new THREE.MeshBasicMaterial({ color: 0x12edff });
const blue  = new THREE.MeshPhongMaterial({ color: 0x1475f7, emissive: 0x03245b });

function ball(parent, x, y, z, a, b, c, material) {
    let m = new THREE.Mesh(new THREE.SphereGeometry(1, 32, 22), material);
    m.position.set(x, y, z);
    m.scale.set(a, b, c);
    parent.add(m);
    return m;
}

function group(parent, x, y, z) {
    let g = new THREE.Group();
    g.position.set(x, y, z);
    parent.add(g);
    return g;
}

function tube(parent, points, r, material) {
    let curve = new THREE.CatmullRomCurve3(points.map(p => new THREE.Vector3(...p)));
    let m = new THREE.Mesh(new THREE.TubeGeometry(curve, 24, r, 8, false), material);
    parent.add(m);
    return m;
}

const robot = group(world, 0, -5, 0);
const head = group(robot, 0, 45, 0);

// Glossy outer helmet
ball(head, 0, 0, 0, 126, 111, 91, white);
ball(head, 0, -4, 19, 119, 96, 86, steel);
ball(head, 0, -4, 28, 113, 90, 82, dark);

// Side speakers and LED rings
for (let s of [-1, 1]) {
    ball(head, s * 122, -5, 0, 22, 43, 38, white);
    ball(head, s * 135, -5, 10, 10, 31, 23, blue);
    ball(head, s * 141, -5, 15, 6, 22, 13, cyan);
}

// Digital animated eyes
let eyes = [];
for (let s of [-1, 1]) {
    eyes.push(ball(head, s * 43, 10, 104, 15, 24, 7, cyan));
    ball(head, s * 43 - 3, 18, 110, 4, 5, 2, white);
}

// Digital speaking mouth & antenna
const lips = ball(head, 0, -35, 103, 24, 5, 5, cyan);
tube(head, [[-30,-30,100],[-13,-39,103],[0,-41,104],[13,-39,103],[30,-30,100]], 2.8, cyan);
tube(head, [[0,96,0],[0,118,0],[12,135,0]], 4, steel);
ball(head, 12, 135, 0, 10, 10, 10, cyan);

// Neck and torso
ball(robot, 0, -66, 0, 36, 38, 31, steel);
ball(robot, 0, -151, 0, 97, 102, 68, white);
ball(robot, 0, -153, 37, 76, 76, 43, dark);
ball(robot, 0, -151, 77, 31, 31, 9, blue);
ball(robot, 0, -151, 85, 21, 21, 5, cyan);
ball(robot, 0, -151, 90, 10, 10, 3, white);

// Articulated arms
const arms = [];
for (let s of [-1, 1]) {
    let shoulder = group(robot, s * 88, -100, 0);
    ball(shoulder, 0, 0, 0, 31, 31, 31, steel);
    let upper = ball(shoulder, s * 25, -34, 0, 25, 54, 25, white);
    upper.rotation.z = s * 0.6;

    let elbow = group(shoulder, s * 51, -66, 0);
    ball(elbow, 0, 0, 0, 22, 22, 22, steel);
    let forearm = ball(elbow, s * 11, 36, 15, 23, 48, 24, white);
    forearm.rotation.z = -s * 0.28;

    let hand = group(elbow, s * 22, 76, 24);
    ball(hand, 0, 0, 0, 25, 26, 18, white);
    for (let j = 0; j < 3; j++) {
        let finger = ball(hand, (j - 1) * 13, 19, 1, 6.5, 16, 7, white);
        finger.rotation.z = (1 - j) * 0.12;
    }
    ball(hand, -s * 21, 4, 8, 9, 15, 8, white);
    arms.push({ shoulder, elbow, hand, s });
}

// Floating holographic DNA
const dna = group(world, -218, 31, -125);
for (let i = 0; i < 18; i++) {
    let angle = i * 0.51;
    let x = Math.cos(angle) * 25, z = Math.sin(angle) * 25, y = i * 12 - 100;
    ball(dna, x, y, z, 4, 4, 4, cyan);
    ball(dna, -x, y, -z, 4, 4, 4, blue);
    tube(dna, [[x, y, z], [0, y, 0], [-x, y, -z]], 0.8, steel);
}

// Chemistry molecule
const mol = group(world, 205, 15, -130);
for (let i = 0; i < 6; i++) {
    let a = i * Math.PI / 3, b = (i + 1) * Math.PI / 3;
    let p = [Math.cos(a) * 37, Math.sin(a) * 37, 0];
    let q = [Math.cos(b) * 37, Math.sin(b) * 37, 0];
    ball(mol, ...p, 8, 8, 8, i % 2 ? cyan : white);
    tube(mol, [p, q], 2, steel);
}

function round(x, y, w, h, r, fill, stroke = null) {
    ctx.beginPath();
    ctx.roundRect(x, y, w, h, r);
    ctx.fillStyle = fill;
    ctx.fill();
    if (stroke) {
        ctx.strokeStyle = stroke;
        ctx.lineWidth = 1.2;
        ctx.stroke();
    }
}

function text(str, x, y, size, color = '#ffffff', weight = 700) {
    ctx.fillStyle = color;
    ctx.font = `${weight} ${size}px Arial, "Liberation Sans", sans-serif`;
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText(str, x, y);
}

function fit(str, x, y, size, maxWidth, color = '#ffffff') {
    ctx.font = `800 ${size}px Arial, "Liberation Sans", sans-serif`;
    while (ctx.measureText(str).width > maxWidth && size > 10) {
        size--;
        ctx.font = `800 ${size}px Arial, "Liberation Sans", sans-serif`;
    }
    text(str, x, y, size, color, 800);
}

function wrapped(str, x, y, maxWidth, size) {
    ctx.font = `700 ${size}px Arial, "Liberation Sans", sans-serif`;
    let words = str.split(' '), lines = [], line = '';
    for (let word of words) {
        let test = line ? line + ' ' + word : word;
        if (ctx.measureText(test).width > maxWidth && line) {
            lines.push(line);
            line = word;
        } else {
            line = test;
        }
    }
    if (line) lines.push(line);
    lines.forEach((l, i) => {
        text(l, x, y + (i - (lines.length - 1) / 2) * (size + 7), size, '#ffffff', 700);
    });
}

function background(t) {
    let g = ctx.createRadialGradient(270, 430, 10, 270, 430, 550);
    g.addColorStop(0, '#164568');
    g.addColorStop(0.6, '#08203b');
    g.addColorStop(1, '#020817');
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 540, 960);

    for (let i = 0; i < 8; i++) {
        let x = i * 80 - 30 + Math.sin(t * 0.3) * 4;
        ctx.strokeStyle = 'rgba(74,184,255,0.09)';
        ctx.lineWidth = 1;
        ctx.beginPath();
        ctx.moveTo(x, 0);
        ctx.lineTo(x, 960);
        ctx.stroke();
    }

    for (let side of [0, 1]) {
        let x = side ? 455 : -8;
        for (let row = 0; row < 3; row++) {
            let y = 560 + row * 75;
            round(x, y, 95, 5, 2, '#245777');
            let colors = ['#155578','#227788','#34496e','#146b80','#26529b','#318387'];
            for (let k = 0; k < 6; k++) {
                let h = 29 + (k * 17 + row * 8) % 31;
                round(x + 4 + k * 14, y - h, 12, h, 2, colors[k]);
                round(x + 6 + k * 14, y - h + 5, 8, 2, 1, '#6ba1bc');
            }
        }
    }

    ctx.globalAlpha = 0.32;
    text('E = mc²', 65, 333, 17, '#81efff');
    text('F = ma', 475, 353, 16, '#81efff');
    text('H₂O', 479, 520, 19, '#81efff');
    text('DNA', 55, 535, 15, '#81efff');
    ctx.globalAlpha = 1;

    for (let i = 0; i < 65; i++) {
        let x = (Math.sin(i * 127.3) * 0.5 + 0.5) * 540;
        let y = ((i * 91 - t * (5 + i % 13)) % 960 + 960) % 960;
        ctx.fillStyle = `rgba(115,231,255,${0.1 + (i % 4) * 0.055})`;
        ctx.beginPath();
        ctx.arc(x, y, 0.8 + i % 3 * 0.45, 0, Math.PI * 2);
        ctx.fill();
    }

    let floor = ctx.createRadialGradient(270, 748, 10, 270, 748, 180);
    floor.addColorStop(0, 'rgba(0,213,255,0.3)');
    floor.addColorStop(1, 'rgba(0,213,255,0)');
    ctx.fillStyle = floor;
    ctx.fillRect(70, 688, 400, 120);
}

function panel(sc, p, t, index) {
    ctx.save();
    let enter = 1 - Math.pow(1 - Math.min(1, p * 9), 3);
    ctx.translate(0, (1 - enter) * -15);
    ctx.globalAlpha = 0.65 + 0.35 * enter;

    round(27, 47, 486, 238, 25, 'rgba(5,20,42,0.91)', 'rgba(65,213,255,0.55)');
    text('N O V A   /   N E E T   M E N T O R', 270, 72, 11, '#53d9ec', 700);

    if (sc.type === 'intro') {
        fit(sc.title, 270, 116, 29, 445);
        ctx.shadowColor = '#00bfff'; ctx.shadowBlur = 25;
        text('550+', 270, 184, 81, '#32edff', 900);
        ctx.shadowBlur = 0;
        text('YOUR NEET MISSION', 270, 249, 17, '#c5eaff');
    } else if (sc.type === 'score') {
        text('TARGET: 560 / 720', 270, 105, 25);
        let rows = [
            ['Biology', 330, 360, '#3bebb5'],
            ['Chemistry', 130, 180, '#42baff'],
            ['Physics', 100, 180, '#bc94ff']
        ];
        rows.forEach((r, i) => {
            let y = 146 + i * 40;
            let progress = index === 2 ? Math.min(1, p * 2) : 1;
            text(r[0], 93, y, 15, '#d7edff');
            round(151, y - 7, 255, 14, 7, '#193552');
            round(151, y - 7, Math.max(1, 255 * r[1] / r[2] * progress), 14, 7, r[3]);
            text(String(Math.round(r[1] * progress)), 462, y, 18, r[3]);
        });
        text('ACCURACY + REVISION', 270, 262, 12, '#6eeeff');
    } else if (sc.type === 'time') {
        text('DAILY STUDY PLAN', 270, 101, 24);
        let rows = [
            ['Biology', '3 hours'], ['Physics', '3 hours'],
            ['Chemistry', '2.5 hours'], ['Revision', '1 hour'], ['Test analysis', '1 hour']
        ];
        rows.forEach((r, i) => {
            let y = 132 + i * 26;
            round(61, y - 10, 418, 22, 6, i % 2 ? '#12314c' : '#102944');
            text(r[0], 150, y, 14, '#e7f7ff');
            text(r[1], 378, y, 14, '#58edff');
        });
        text('SLEEP: 7–8 HOURS', 270, 266, 13, '#3bebb5');
    } else if (sc.type === 'end') {
        text('YOUR WHITE COAT AWAITS', 270, 106, 19, '#d8f6ff');
        ctx.shadowColor = '#00dcff'; ctx.shadowBlur = 22;
        text('550+ NEET', 270, 167, 48, '#ffffff', 900);
        text('START TODAY.', 270, 222, 42, '#20efff', 900);
        ctx.shadowBlur = 0;
        text('BELIEVE • PRACTISE • REVISE', 270, 264, 12, '#a2deff');
    } else {
        let content = {
            bio: ['BIOLOGY', 'NCERT line by line', 'Diagrams and tables', '100–150 MCQs daily'],
            chem: ['CHEMISTRY', 'Inorganic: NCERT', 'Organic: Mechanisms', 'Physical: Numericals'],
            physics: ['PHYSICS', 'Modern Physics', 'Electricity and Optics', 'Formulas and PYQs'],
            motivate: ['YOUR MINDSET', 'No more comparisons', 'Learn from mistakes', 'Consistency wins']
        }[sc.type];
        fit(sc.title, 270, 112, 25, 445, '#37eaff');
        for (let i = 1; i < 4; i++) {
            let y = 143 + (i - 1) * 39;
            round(68, y, 404, 32, 8, '#11324e');
            text('✓', 92, y + 16, 19, '#40efbd');
            text(content[i], 280, y + 16, 17, '#f2f8ff');
        }
        text(content[0], 270, 268, 12, '#8fc8eb');
    }
    ctx.restore();
}

function coat(t) {
    ctx.save();
    ctx.translate(270, 573 + Math.sin(t * 2) * 3);
    let g = ctx.createLinearGradient(-170, 0, 170, 0);
    g.addColorStop(0, '#bcdaef'); g.addColorStop(0.4, '#ffffff');
    g.addColorStop(0.7, '#eff7ff'); g.addColorStop(1, '#9dbed8');

    ctx.shadowColor = 'rgba(0,0,0,0.38)'; ctx.shadowBlur = 15;
    ctx.beginPath();
    ctx.moveTo(-50,-12); ctx.lineTo(-142,3); ctx.lineTo(-177,85);
    ctx.lineTo(-135,103); ctx.lineTo(-105,55); ctx.lineTo(-98,177);
    ctx.lineTo(98,177); ctx.lineTo(105,55); ctx.lineTo(135,103);
    ctx.lineTo(177,85); ctx.lineTo(142,3); ctx.lineTo(50,-12);
    ctx.closePath();
    ctx.fillStyle = g; ctx.fill();
    ctx.shadowBlur = 0; ctx.strokeStyle = '#aac9dd'; ctx.lineWidth = 2; ctx.stroke();

    ctx.beginPath();
    ctx.moveTo(-49,-12); ctx.lineTo(0,66); ctx.lineTo(49,-12); ctx.lineTo(0,-23);
    ctx.closePath(); ctx.fillStyle = '#183656'; ctx.fill();

    for (let s of [-1, 1]) {
        ctx.beginPath();
        ctx.moveTo(s*48,-13); ctx.lineTo(s*66,29); ctx.lineTo(s*35,28);
        ctx.lineTo(s*49,47); ctx.lineTo(0,85);
        ctx.closePath(); ctx.fillStyle = '#f5fbff'; ctx.fill(); ctx.stroke();
    }
    for (let i = 0; i < 4; i++) {
        ctx.beginPath(); ctx.arc(0, 93 + i * 21, 3, 0, Math.PI * 2);
        ctx.fillStyle = '#98b4c9'; ctx.fill();
    }
    round(40, 62, 41, 34, 3, '#e4f0fa', '#a9c4d9');
    round(57, 66, 7, 20, 1, '#16aeae');
    round(50, 73, 21, 7, 1, '#16aeae');

    for (let s of [-1, 1]) {
        round(s * 136 - 21, -19, 42, 29, 14, '#e8f7ff', '#92c1df');
        for (let j = 0; j < 3; j++) {
            round(s * 136 - 15 + j * 11, -5, 9, 19, 5, '#f6fcff', '#aacbe1');
        }
    }
    ctx.restore();
}

function draw(frame) {
    let t = frame / FPS;

    let index = scenes.length - 1;
    for (let i = 0; i < scenes.length; i++) {
        if (t >= scenes[i].start && t < scenes[i].end) {
            index = i;
            break;
        }
    }
    let sc = scenes[index];
    let p = Math.max(0, Math.min(1, (t - sc.start) / Math.max(0.001, sc.end - sc.start)));
    let m = mouthData[Math.min(frame, mouthData.length - 1)] || 0;

    robot.position.y = -5 + Math.sin(t * 2.2) * 8;
    robot.rotation.y = Math.sin(t * 0.9) * 0.08;

    head.rotation.y = Math.sin(t * 1.3) * 0.14;
    head.rotation.x = Math.sin(t * 2.1) * 0.05 + (sc.type === 'motivate' ? -0.04 : 0);
    head.rotation.z = Math.sin(t * 0.8) * 0.04;

    let blinkPhase = t % 3.6;
    let eyeScaleY = blinkPhase > 3.44
        ? Math.max(2, 24 * Math.abs((blinkPhase - 3.52) / 0.08))
        : 24;
    for (let eye of eyes) eye.scale.y = eyeScaleY;

    lips.scale.y = 4 + m * 15;
    lips.scale.x = 24 - m * 4;

    let showCoat = (sc.type === 'end');
    for (let arm of arms) {
        arm.shoulder.visible = !showCoat;
        if (!showCoat) {
            let energy = 0.08 + m * 0.14;
            if (sc.type === 'intro' && arm.s === 1) {
                arm.shoulder.rotation.z = 0.35 + Math.sin(t * 7) * 0.18;
                arm.elbow.rotation.z = -0.25 + Math.sin(t * 7) * 0.25;
            } else {
                arm.shoulder.rotation.z = arm.s * Math.sin(t * 2.4 + arm.s) * energy;
                arm.elbow.rotation.z = -arm.s * Math.cos(t * 2.8) * (energy * 0.9);
            }
            arm.hand.rotation.z = Math.sin(t * 3.2 + arm.s) * 0.12;
        }
    }

    dna.rotation.y = t * 0.9;
    dna.position.y = 31 + Math.sin(t * 1.4) * 10;

    mol.rotation.z = t * 0.6;
    mol.rotation.y = Math.sin(t * 0.8) * 0.5;
    mol.position.y = 15 + Math.cos(t * 1.2) * 10;

    renderer.render(world, camera);

    ctx.setTransform(2, 0, 0, 2, 0, 0);
    ctx.clearRect(0, 0, 540, 960);

    background(t);
    ctx.drawImage(renderer.domElement, 0, 0, 540, 960);
    if (showCoat) coat(t);
    panel(sc, p, t, index);

    round(27, 782, 486, 118, 20, 'rgba(5,20,42,0.88)', 'rgba(65,213,255,0.45)');
    wrapped(sc.text, 270, 841, 444, 18);

    let totalDur = scenes[scenes.length - 1].end;
    let totalProg = Math.min(1, t / Math.max(0.001, totalDur));
    round(27, 918, 486, 6, 3, 'rgba(255,255,255,0.14)');
    round(27, 918, Math.max(6, 486 * totalProg), 6, 3, '#20efff');
}

window.renderFrame = function(frame) {
    draw(frame);
    return out.toDataURL('image/jpeg', 0.94).split(',')[1];
};
"""


async def main():
    import numpy as np
    import requests
    import edge_tts
    from scipy.io.wavfile import write
    from playwright.async_api import async_playwright

    # 1. Generate narration
    print("🎙️ Generating narration...")

    async def generate_voice():
        for i, scene in enumerate(SCENES):
            voice = edge_tts.Communicate(scene[2], "en-IN-NeerjaNeural", rate="+4%")
            await voice.save(f"voice{i}.mp3")

    try:
        await asyncio.wait_for(generate_voice(), timeout=160)
        neural = True
    except Exception:
        print("Using offline synthesized narration instead.")
        neural = False

    pieces, timeline, cursor = [], [], 0

    for i, scene in enumerate(SCENES):
        if neural:
            source = f"voice{i}.mp3"
        else:
            source = f"voice{i}.wav"
            subprocess.run(
                ["espeak-ng", "-v", "en-us+f3", "-s", "157", "-w", source, scene[2]],
                check=True,
            )

        raw = subprocess.check_output([
            "ffmpeg", "-loglevel", "error", "-i", source,
            "-f", "f32le", "-ar", str(SR), "-ac", "1", "-"
        ])
        audio = np.frombuffer(raw, dtype=np.float32).copy()
        audio /= max(0.01, float(np.max(np.abs(audio))))
        audio *= 0.78

        part = np.concatenate([audio, np.zeros(int(SR * 0.32), dtype=np.float32)])
        start = cursor / SR
        cursor += len(part)

        timeline.append({
            "type": scene[0], "title": scene[1], "text": scene[2],
            "start": start, "end": cursor / SR
        })
        pieces.append(part)

    speech = np.concatenate(pieces)
    duration = len(speech) / SR

    # 2. Compose background music
    print("🎵 Composing background music...")
    music = np.zeros_like(speech)
    chords = [
        [130.81, 164.81, 196.00],
        [110.00, 130.81, 164.81],
        [87.31, 110.00, 130.81],
        [98.00, 123.47, 146.83],
    ]
    beat = 0.65

    for n in range(int(duration / beat) + 1):
        start = int(n * beat * SR)
        end = min(len(music), start + int(2.8 * SR))
        if end <= start:
            continue
        t = np.arange(end - start) / SR
        chord = chords[(n // 4) % 4]
        freq = chord[n % 3]
        env = (1 - np.exp(-t * 12)) * np.exp(-t * 1.9)
        piano = np.sin(2 * np.pi * freq * 2 * t) + 0.28 * np.sin(2 * np.pi * freq * 4 * t)
        music[start:end] += 0.035 * piano * env
        if n % 4 == 0:
            for f_hz in chord:
                music[start:end] += 0.015 * np.sin(2 * np.pi * f_hz * t) * np.sin(np.pi * t / 2.8) ** 2
        if n % 2 == 0:
            music[start:end] += 0.035 * np.sin(2 * np.pi * 55 * t) * np.exp(-t * 6)

    fade = np.linspace(0, 1, min(SR * 2, len(music)))
    music[:len(fade)] *= fade
    music[-len(fade):] *= fade[::-1]

    mix = np.clip(speech + music, -0.98, 0.98)
    write("nova_audio.wav", SR, (mix * 32767).astype(np.int16))

    frames = math.ceil(duration * FPS)
    mouth = []
    for f in range(frames):
        chunk = speech[int(f * SR / FPS):int((f + 1) * SR / FPS)]
        level = float(np.sqrt(np.mean(chunk ** 2))) if len(chunk) else 0.0
        mouth.append(round(min(1.0, level * 8.0), 4))

    print(f"🎬 Video duration: {duration:.1f}s ({frames} frames)")

    # 3. Fetch Three.js r159 and build scene HTML
    url = "https://cdn.jsdelivr.net/npm/three@0.159.0/build/three.min.js"
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    three = response.text

    script_js = (
        HTML_BODY
        .replace("__SCENES__", json.dumps(timeline))
        .replace("__MOUTH__", json.dumps(mouth))
        .replace("__FPS__", str(FPS))
    )

    html = (
        '<!DOCTYPE html>\n<html>\n'
        '<body style="margin:0;background:#020918">\n'
        '<canvas id="out" width="1080" height="1920"></canvas>\n'
        '<script>\n' + three + '\n</script>\n'
        '<script>\n' + script_js + '\n</script>\n'
        '</body>\n</html>\n'
    )

    scene_path = os.path.abspath("nova_scene.html")
    with open(scene_path, "w", encoding="utf-8") as fh:
        fh.write(html)

    # 4. Render frames via Playwright and pipe directly to FFmpeg
    print(f"🖥️ Rendering {frames} frames at 1080x1920 ({FPS} FPS)...")

    ffmpeg_cmd = [
        "ffmpeg", "-y", "-loglevel", "error",
        "-f", "image2pipe", "-vcodec", "mjpeg", "-framerate", str(FPS), "-i", "-",
        "-i", "nova_audio.wav",
        "-c:v", "libx264", "-preset", "medium", "-crf", "18",
        "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k",
        "-movflags", "+faststart",
        "-shortest",
        OUTPUT_VIDEO,
    ]

    proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    js_errors = []

    async with async_playwright() as p:
        browser = await p.chromium.launch(
            headless=True,
            args=[
                "--use-gl=angle",
                "--use-angle=swiftshader",
                "--enable-webgl",
                "--ignore-gpu-blocklist",
                "--no-sandbox",
            ],
        )
        try:
            page = await browser.new_page(viewport={"width": 1080, "height": 1920})
            page.on("pageerror", lambda err: js_errors.append(str(err)))
            await page.goto(f"file://{scene_path}", wait_until="load")

            if js_errors:
                raise RuntimeError("Browser JS error:\n" + "\n".join(js_errors))

            for f in range(frames):
                b64_jpg = await page.evaluate("(f) => window.renderFrame(f)", f)
                proc.stdin.write(base64.b64decode(b64_jpg))
                if (f + 1) % (FPS * 5) == 0 or f == frames - 1:
                    print(f"  Rendered {f + 1}/{frames} frames ({(f + 1) / frames * 100:.0f}%)")
        finally:
            await browser.close()
            if proc.stdin:
                proc.stdin.close()

    stderr_out = proc.stderr.read().decode("utf-8", errors="replace")
    ret = proc.wait()
    if ret != 0:
        raise RuntimeError(f"FFmpeg failed (code {ret}): {stderr_out}")

    print(f"✅ Done! Video saved to {os.path.abspath(OUTPUT_VIDEO)}")


if __name__ == "__main__":
    setup_dependencies()
    asyncio.run(main())
