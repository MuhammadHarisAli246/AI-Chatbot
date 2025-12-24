const chatBox = document.getElementById("chat-box");
const input = document.getElementById("user-input");

input.addEventListener("keydown", e => {
    if (e.key === "Enter") send();
});

function addMsg(text, cls) {
    const div = document.createElement("div");
    div.className = `msg ${cls}`;
    div.innerHTML = text;
    chatBox.appendChild(div);
    chatBox.scrollTop = chatBox.scrollHeight;
}

function send() {
    const text = input.value.trim();
    if (!text) return;

    addMsg(text, "user");
    input.value = "";

    fetch("/chat", {
        method:"POST",
        headers:{ "Content-Type":"application/json" },
        body:JSON.stringify({ message:text })
    })
    .then(res=>res.json())
    .then(data=>{
        addMsg(data.reply, "bot");
    });
}
