const username = document.getElementById("username");
const password = document.getElementById("password");

async function register() {
    const response = await fetch("http://127.0.0.1:8000/account/register", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            username: username.value,
            password: password.value
        })
    });
    const data = await response.json();
    console.log(data);
    document.getElementById("message").textContent = data.message || data.detail;
}