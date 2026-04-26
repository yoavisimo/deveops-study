/* Browser UI only; form submission is handled by the Python backend (POST /api/submit). */
(function () {
  const form = document.getElementById("form");
  const nameInput = document.getElementById("name");
  const emailInput = document.getElementById("email");
  const errorEl = document.getElementById("error");
  const resultEl = document.getElementById("result");

  function hideOutputs() {
    errorEl.classList.add("hidden");
    resultEl.classList.add("hidden");
    errorEl.textContent = "";
    resultEl.textContent = "";
  }

  form.addEventListener("submit", async function (e) {
    e.preventDefault();
    hideOutputs();

    if (!form.checkValidity()) {
      form.reportValidity();
      return;
    }

    const name = nameInput.value.trim();
    const email = emailInput.value.trim();

    try {
      const res = await fetch("/api/submit", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name, email }),
      });
      const data = await res.json().catch(function () {
        return null;
      });
      if (!data) {
        errorEl.textContent = "Unexpected response from server.";
        errorEl.classList.remove("hidden");
        return;
      }
      if (!res.ok || data.ok === false) {
        errorEl.textContent = data.error || "Request failed.";
        errorEl.classList.remove("hidden");
        return;
      }
      resultEl.textContent = data.display || "";
      resultEl.classList.remove("hidden");
    } catch (err) {
      errorEl.textContent = "Network error. Is the server running?";
      errorEl.classList.remove("hidden");
    }
  });
})();
