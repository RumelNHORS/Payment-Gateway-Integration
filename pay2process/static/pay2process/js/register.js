document.getElementById("registerForm").addEventListener("submit", async function (e) {
    e.preventDefault();

    const payload = {
        username: document.getElementById("username").value,
        first_name: document.getElementById("first_name").value,
        last_name: document.getElementById("last_name").value,
        email: document.getElementById("email").value,
        password: document.getElementById("password").value,
        password2: document.getElementById("password2").value
    };

    try {
        const res = await fetch("/api/register/", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify(payload)
        });

        const data = await res.json();
        const msgEl = document.getElementById("message");

        if (res.ok) {
            msgEl.innerHTML = `<div class="alert alert-success">${data.message || "Registration successful!"}</div>`;
            setTimeout(() => window.location.href = "/login-page/", 1000);
        } else {
            let errors = "";
            // data can be {field: [errors]} or just error string
            if (typeof data === 'object') {
                for (let key in data) {
                    if (Array.isArray(data[key])) {
                        data[key].forEach(err => {
                            errors += `<p><strong>${key}:</strong> ${err}</p>`;
                        });
                    } else {
                        errors += `<p><strong>${key}:</strong> ${data[key]}</p>`;
                    }
                }
            } else {
                errors = data.toString();
            }
            msgEl.innerHTML = `<div class="alert alert-danger">${errors}</div>`;
        }
    } catch (error) {
        document.getElementById("message").innerHTML = `<div class="alert alert-danger">An error occurred. Please try again.</div>`;
        console.error("Register error:", error);
    }
});
