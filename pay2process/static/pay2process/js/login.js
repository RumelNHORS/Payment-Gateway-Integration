document.getElementById("loginForm").addEventListener("submit", async function (e) {
    e.preventDefault();

    const payload = {
        username: document.getElementById("username").value,
        password: document.getElementById("password").value
    };

    try {
        const res = await fetch("/api/login/", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify(payload)
        });

        const data = await res.json();
        const msgEl = document.getElementById("message");

        if (res.ok && data.result && data.result.access) {
            localStorage.setItem("access", data.result.access);
            localStorage.setItem("refresh", data.result.refresh);
            msgEl.innerHTML = `<div class="alert alert-success">${data.message || "Login successful!"}</div>`;
            setTimeout(() => window.location.href = "/dashboard/", 1000);
        } else {
            msgEl.innerHTML = `<div class="alert alert-danger">${data.message || data.detail || "Invalid credentials."}</div>`;
        }
    } catch (error) {
        document.getElementById("message").innerHTML = `<div class="alert alert-danger">An error occurred. Please try again.</div>`;
        console.error("Login error:", error);
    }
});
