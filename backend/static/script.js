document.addEventListener("DOMContentLoaded", function () {
  const chatForm = document.getElementById("chat-form");
  const userInput = document.getElementById("user-input");
  const chatBox = document.getElementById("chat-box");

  chatForm.addEventListener("submit", async function (e) {
    e.preventDefault();

    const userMessage = userInput.value.trim();
    if (!userMessage) return;

    // Append user message
    appendMessage("User", userMessage, "text-right");

    userInput.value = "";
    userInput.disabled = true;

    try {
      const response = await fetch("/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({ message: userMessage })
      });

      const data = await response.json();
      appendMessage("Jarvis", data.response, "text-left");
    } catch (error) {
      appendMessage("Error", "Failed to get response from server.", "text-left text-red-400");
    }

    userInput.disabled = false;
    userInput.focus();
  });

  function appendMessage(sender, text, align) {
    const messageDiv = document.createElement("div");
    messageDiv.className = `p-3 rounded-lg ${align} bg-gray-700 max-w-xl`;
    messageDiv.innerHTML = `<strong>${sender}:</strong> ${text}`;
    chatBox.appendChild(messageDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
  }
});
