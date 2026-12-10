
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>Happy Birthday Shenbaga Devi ❤️</title>

<style>
:root {
    --pink: #e75491;
    --dark: #873858;
    --light: #fff0f6;
    --gold: #e8b75b;
}

* {
    box-sizing: border-box;
}

body {
    margin: 0;
    font-family: Georgia, serif;
    color: var(--dark);
    text-align: center;
    background: linear-gradient(
        135deg, #fff0f5, #ffd8e8, #fff8fb
    );
    overflow-x: hidden;
}

header {
    min-height: 85vh;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    padding: 30px 18px;
    background:
      radial-gradient(circle at top, #ffffffaa, transparent 60%);
}

h1 {
    font-size: clamp(38px, 8vw, 68px);
    margin-bottom: 12px;
    animation: glow 2s infinite alternate;
}

@keyframes glow {
    from { text-shadow: 0 0 5px #f9a9c8; }
    to { text-shadow: 0 0 24px #e75491; }
}

h2 {
    color: #c13f78;
}

section {
    max-width: 950px;
    margin: 28px auto;
    padding: 35px 20px;
    width: calc(100% - 24px);
    background: #ffffffdf;
    border: 1px solid #ffd1e1;
    border-radius: 26px;
    box-shadow: 0 12px 35px #b84a771c;
}

button {
    border: none;
    padding: 13px 23px;
    margin: 7px;
    border-radius: 30px;
    color: white;
    background: linear-gradient(135deg, #ef70a4, #ca3978);
    font-size: 15px;
    cursor: pointer;
    transition: .25s;
}

button:hover {
    transform: translateY(-3px) scale(1.03);
    box-shadow: 0 8px 18px #d64b852e;
}

.music-player {
    max-width: 600px;
    margin: 20px auto;
    padding: 22px;
    border-radius: 20px;
    background: #fff1f7;
}

select, input, textarea {
    max-width: 500px;
    width: 100%;
    padding: 13px;
    border: 1px solid #e8a6c1;
    border-radius: 12px;
    margin: 8px;
    font: inherit;
}

textarea {
    min-height: 120px;
}

.balloons {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 18px;
    max-width: 650px;
    margin: 25px auto;
}

.balloon {
    font-size: 43px;
    padding: 12px 4px;
    cursor: pointer;
    border-radius: 50%;
    animation: float 2s infinite alternate;
    user-select: none;
}

.balloon:nth-child(even) {
    animation-delay: .6s;
}

.balloon.popped {
    animation: pop .3s forwards;
    pointer-events: none;
}

@keyframes float {
    to { transform: translateY(-13px); }
}

@keyframes pop {
    to {
        transform: scale(1.7);
        opacity: 0;
    }
}

#complimentPopup {
    display: none;
    position: fixed;
    inset: 0;
    z-index: 100;
    background: #411629a8;
    justify-content: center;
    align-items: center;
    padding: 18px;
}

.popup-card {
    width: 100%;
    max-width: 430px;
    background: linear-gradient(145deg, #fff, #ffe6f0);
    border-radius: 25px;
    padding: 35px 20px;
    box-shadow: 0 15px 60px #0004;
    animation: appear .45s ease;
}

@keyframes appear {
    from { transform: scale(.5); opacity: 0; }
    to { transform: scale(1); opacity: 1; }
}

.popup-heart {
    font-size: 48px;
    animation: heartBeat 1s infinite;
}

@keyframes heartBeat {
    50% { transform: scale(1.2); }
}

#popupEnglish {
    font-size: 25px;
    color: #c13f78;
}

#popupTamil {
    font-size: 23px;
    color: #a52f68;
    line-height: 1.6;
}

.cake {
    font-size: 105px;
    margin: 15px;
}

.gallery {
    display: flex;
    justify-content: center;
    flex-wrap: wrap;
    gap: 12px;
}

.gallery img {
    width: min(230px, 90%);
    height: 220px;
    object-fit: cover;
    border-radius: 18px;
    box-shadow: 0 8px 20px #0002;
}

footer {
    padding: 35px 15px;
}

@media(max-width:550px) {
    .balloons {
        grid-template-columns: repeat(3, 1fr);
    }
}
</style>
</head>

<body>

<header>
    <div style="font-size:65px">💗🌸💗</div>

    <h1>Happy Birthday!</h1>

    <h2>My Dear Shenbaga Devi</h2>

    <h3>25 December 2026</h3>

    <p>
      A little world of happiness, created especially for you.
    </p>

    <p>With love, Chandrakanth ❤️</p>

    <button onclick="document.getElementById('balloonSection')
      .scrollIntoView({behavior:'smooth'})">
      Open Your Birthday Surprise 💝
    </button>
</header>

<!-- MUSIC -->

<section id="musicSection">

    <h2>🎵 Your Special Music Corner</h2>

    <p>
      Every melody carries a little piece of my heart.
    </p>

    <div class="music-player">

        <select id="musicSelect" onchange="changeMusic()">
            <option value="tamil-melody.mp3">
                Tamil Melody Instrumental 🌸
            </option>

            <option value="tamil-romantic-instrumental.mp3">
                Tamil Romantic Instrumental 💗
            </option>

            <option value="birthday-piano.mp3">
                Birthday Piano Melody 🎂
            </option>
        </select>

        <audio id="music" controls loop style="width:100%">
            <source src="/static/audio/tamil-melody.mp3"
                    type="audio/mpeg">
        </audio>

        <p>Choose your favourite melody ❤️</p>

        <button onclick="toggleMusic()">
            Play / Pause Music 🎶
        </button>

    </div>
</section>

<!-- BALLOONS -->

<section id="balloonSection">

    <h2>🎈 12 Little Reasons Why You're Special</h2>

    <p>
      Tap each balloon and discover a little message from me.
    </p>

    <div class="balloons" id="balloonArea"></div>

    <p id="balloonCount">12 beautiful surprises waiting for you!</p>

</section>

<!-- BALLOON POPUP -->

<div id="complimentPopup"
     onclick="closePopup(event)">

    <div class="popup-card">

        <div class="popup-heart">💗</div>

        <h2>A Little Message For You</h2>

        <h3 id="popupEnglish"></h3>

        <p id="popupTamil"></p>

        <div style="font-size:35px">🌹✨💕</div>

        <button onclick="closePopup()">
            Close With Love ❤️
        </button>

    </div>
</div>

<!-- CAKE -->

<section>

    <h2>🎂 Your Birthday Cake</h2>

    <div class="cake" id="cake">🎂</div>

    <p id="cakeMessage">
      Close your eyes and make a beautiful wish!
    </p>

    <button onclick="blowCandles()">
      Blow Candles 🕯️
    </button>

    <button onclick="cutCake()">
      Cut Your Cake 🔪
    </button>

</section>

<!-- WISHES -->

<section>

    <h2>💌 My Birthday Wishes</h2>

    <p>
      May your life be filled with endless happiness.
    </p>

    <p>
      May your dreams become reality and your smile
      never disappear.
    </p>

    <p>
      You deserve every beautiful thing this world has to offer.
    </p>

    <h2>இனிய பிறந்தநாள் வாழ்த்துக்கள்! ❤️</h2>

    <p>
      உன் வாழ்க்கை முழுவதும் சந்தோஷமும்,
      அன்பும், அழகான நினைவுகளும் நிறைந்திருக்கட்டும்.
    </p>

</section>

<!-- PHOTOS -->

<section>

    <h2>📸 Our Beautiful Memories</h2>

    <p>Add your favourite photographs.</p>

    <input type="file"
           id="photo"
           accept="image/png,image/jpeg,image/webp,image/gif">

    <br>

    <button onclick="uploadPhoto()">
      Add Our Photograph 💗
    </button>

    <div class="gallery" id="gallery"></div>

    <p id="photoStatus"></p>

</section>

<!-- LOVE LETTER -->

<section>

    <h2>💗 A Letter From Chandrakanth</h2>

    <p>My Dear Shenbaga Devi,</p>

    <p>
      On this beautiful day, I just want to remind you
      how special you are.
    </p>

    <p>
      Your smile makes ordinary moments beautiful.
      I wish you happiness, peace, success and
      countless reasons to smile.
    </p>

    <p>
      May this birthday become one of your
      sweetest memories.
    </p>

    <h2>With all my love,</h2>

    <h2>Chandrakanth ❤️</h2>

</section>

<!-- REPLY -->

<section>

    <h2>💌 Your Reply</h2>

    <p>I am waiting to hear what you think!</p>

    <input id="replyName"
           value="Shenbaga Devi"
           placeholder="Your name">

    <textarea id="replyMessage"
              placeholder="Write something for me..."></textarea>

    <br>

    <button onclick="saveReply()">
      Save Your Reply ❤️
    </button>

    <button onclick="shareReply()">
      Share On WhatsApp 💚
    </button>

    <p id="replyStatus"></p>

</section>

<footer>
    <h2>Made With Endless Love ❤️</h2>
    <p>From Chandrakanth to Shenbaga Devi</p>
    <p>25 December 2026 🌹</p>
</footer>

<script>

// 12 PERSONALIZED BALLOON MESSAGES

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

const balloonArea = document.getElementById("balloonArea");

let poppedCount = 0;

compliments.forEach((message, index) => {

    const balloon = document.createElement("div");

    balloon.className = "balloon";
    balloon.textContent = "🎈";

    balloon.setAttribute("role", "button");
    balloon.setAttribute("tabindex", "0");
    balloon.setAttribute("aria-label", "Open birthday message " + (index + 1));

    function popBalloon() {

        if (balloon.classList.contains("popped")) {
            return;
        }

        balloon.classList.add("popped");

        poppedCount++;

        document.getElementById("balloonCount").textContent =
            poppedCount === 12
            ? "You opened all 12 surprises! I love you! ❤️"
            : (12 - poppedCount) + " beautiful surprises remaining! 💗";

        document.getElementById("popupEnglish").textContent =
            message.english;

        document.getElementById("popupTamil").textContent =
            message.tamil;

        document.getElementById("complimentPopup").style.display =
            "flex";
    }

    balloon.onclick = popBalloon;

    balloon.onkeydown = function(event) {
        if (event.key === "Enter" || event.key === " ") {
            event.preventDefault();
            popBalloon();
        }
    };

    balloonArea.appendChild(balloon);

});

function closePopup(event) {

    if (event && event.target !==
        document.getElementById("complimentPopup")) {
        return;
    }

    document.getElementById("complimentPopup").style.display =
        "none";
}

// MUSIC

function changeMusic() {

    const music = document.getElementById("music");

    const selected =
        document.getElementById("musicSelect").value;

    music.src = "/static/audio/" + selected;

    music.load();

    music.play().catch(() => {
        alert("Tap Play to start the selected music.");
    });

}

function toggleMusic() {

    const music = document.getElementById("music");

    if (music.paused) {
        music.play().catch(() => {
            alert("Please tap the audio player's Play button.");
        });
    } else {
        music.pause();
    }

}

// CAKE

function blowCandles() {

    document.getElementById("cake").textContent = "🎂✨";

    document.getElementById("cakeMessage").textContent =
        "Your wishes are travelling to the universe! 💗";

}

function cutCake() {

    document.getElementById("cake").textContent = "🍰";

    document.getElementById("cakeMessage").textContent =
        "The sweetest birthday cake for the sweetest girl! ❤️";

}

// PHOTO UPLOAD

async function uploadPhoto() {

    const file = document.getElementById("photo").files[0];

    const status = document.getElementById("photoStatus");

    if (!file) {
        status.textContent = "Please select a photograph first.";
        return;
    }

    const formData = new FormData();

    formData.append("photo", file);

    status.textContent = "Uploading photograph...";

    try {

        const response = await fetch("/upload-photo", {
            method: "POST",
            body: formData
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Upload failed.");
        }

        const image = document.createElement("img");

        image.src = result.url;
        image.alt = "Birthday memory";

        document.getElementById("gallery").appendChild(image);

        status.textContent = "Your photograph has been added! ❤️";

    } catch (error) {

        status.textContent = error.message;

    }

}

// SAVE REPLY

async function saveReply() {

    const name = document.getElementById("replyName").value;

    const message =
        document.getElementById("replyMessage").value;

    const status = document.getElementById("replyStatus");

    if (!message.trim()) {
        status.textContent = "Please write your reply first.";
        return;
    }

    status.textContent = "Saving your reply...";

    try {

        const response = await fetch("/api/reply", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                name: name,
                message: message
            })

        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Unable to save reply.");
        }

        status.textContent = "Your reply has been saved! ❤️";

    } catch (error) {

        status.textContent = error.message;

    }

}

// WHATSAPP

function shareReply() {

    const name = document.getElementById("replyName").value;

    const message =
        document.getElementById("replyMessage").value;

    if (!message.trim()) {
        alert("Please write your reply first.");
        return;
    }

    const text =
        "Birthday reply from " + name + ":\n" + message;

    const url =
        "https://wa.me/?text=" + encodeURIComponent(text);

    window.open(url, "_blank");

}

</script>

</body>
</html>
