from flask import Flask, render_template_string

app = Flask(__name__)

html_code = """
<!DOCTYPE html>
<html lang="ar">
<head>
<meta charset="UTF-8">
<title>Be My Valentine ❤️</title>

<style>
body {
    margin: 0;
    overflow: hidden;
    font-family: Arial;
    text-align: center;
    background: linear-gradient(135deg, #ff758c, #ff7eb3);
}

h1 {
    margin-top: 80px;
    color: white;
    font-size: 45px;
    text-shadow: 2px 2px 10px #ff4d6d;
}

button {
    padding: 15px 30px;
    font-size: 22px;
    border: none;
    border-radius: 15px;
    cursor: pointer;
    position: absolute;
    transition: 0.3s;
}

#yes {
    background: #ff1e56;
    color: white;
    left: 40%;
    top: 50%;
}

#no {
    background: #444;
    color: white;
    left: 55%;
    top: 50%;
}

#message {
    display: none;
    color: white;
    font-size: 28px;
    margin-top: 200px;
    padding: 20px;
    animation: fadeIn 2s ease-in-out;
}

@keyframes fadeIn {
    from {opacity: 0;}
    to {opacity: 1;}
}

.heart {
    position: fixed;
    top: -10px;
    color: red;
    font-size: 20px;
    animation: fall linear forwards;
}

@keyframes fall {
    to {
        transform: translateY(100vh);
        opacity: 0;
    }
}
</style>
</head>

<body>

<h1>Will you be my Valentine? 💘</h1>

<button id="yes" onclick="acceptLove()">Yes 💖</button>
<button id="no" onmouseover="moveNo()">No 😢</button>

<div id="message">
    💕 من أول لحظة شوفتك فيها  
    🌹 حسيت إن الدنيا ابتسمتلي  
    ✨ وجودك بيخليني أحلم أكتر  
    💘 قلبي اختارك ومش ناوي يغير رأيه  
    ❤️ أنت/ي أحلى حاجة حصلتلي  
    💞 موافقة تبقي ماي فلانتين للأبد؟  
</div>

<audio id="music" loop>
  <source src="https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3" type="audio/mpeg">
</audio>

<script>
let yesBtn = document.getElementById("yes");
let noBtn = document.getElementById("no");
let size = 22;

function moveNo() {
    let x = Math.random() * (window.innerWidth - 100);
    let y = Math.random() * (window.innerHeight - 100);
    noBtn.style.left = x + "px";
    noBtn.style.top = y + "px";

    size += 5;
    yesBtn.style.fontSize = size + "px";
    yesBtn.style.padding = (15 + size/5) + "px";
}

function acceptLove() {
    document.getElementById("message").style.display = "block";
    yesBtn.style.display = "none";
    noBtn.style.display = "none";
    document.getElementById("music").play();
    confettiEffect();
}

function createHeart() {
    let heart = document.createElement("div");
    heart.classList.add("heart");
    heart.innerHTML = "💖";
    heart.style.left = Math.random() * 100 + "vw";
    heart.style.animationDuration = (Math.random() * 3 + 2) + "s";
    document.body.appendChild(heart);

    setTimeout(() => {
        heart.remove();
    }, 5000);
}

setInterval(createHeart, 300);

function confettiEffect() {
    for (let i = 0; i < 150; i++) {
        let conf = document.createElement("div");
        conf.innerHTML = "💗";
        conf.style.position = "fixed";
        conf.style.left = Math.random() * 100 + "vw";
        conf.style.top = Math.random() * 100 + "vh";
        conf.style.fontSize = "25px";
        document.body.appendChild(conf);

        setTimeout(() => {
            conf.remove();
        }, 3000);
    }
}
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html_code)

if __name__ == "__main__":
    app.run(debug=True)