function sendMessage() {
    const userInput = document.getElementById("user-input").value;
    const chatBox = document.getElementById("chat-box");
    chatBox.innerHTML += `<p>You: ${userInput}</p>`;

    fetch("/recommend", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ mood: userInput.toLowerCase() })
    })
    .then(response => response.json())
    .then(data => {
        chatBox.innerHTML += `<p>Bot: Here are some ${userInput} songs:</p>`;
        data.forEach(song => {
            chatBox.innerHTML += `
                <p>${song.name} by ${song.artist} - 
                <a href="${song.youtube_link}" target="_blank">YouTube</a></p>`;
        });
    });
}
