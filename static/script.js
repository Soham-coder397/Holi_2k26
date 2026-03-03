function colorSplash() {
    for (let i = 0; i < 80; i++) {

        let fire = document.createElement("div");
        fire.className = "fire";

        fire.style.left = window.innerWidth/2 + "px";
        fire.style.top = window.innerHeight/2 + "px";

        fire.style.backgroundColor =
            "hsl(" + Math.random() * 360 + ", 100%, 50%)";

        let x = (Math.random() - 0.5) * 600;
        let y = (Math.random() - 0.5) * 600;

        fire.style.transform = `translate(${x}px, ${y}px)`;

        document.body.appendChild(fire);

        setTimeout(() => {
            fire.remove();
        }, 1000);
    }
}