document
  .getElementById("fraudForm")
  .addEventListener("submit", async function (e) {
    e.preventDefault();

    const time = document.getElementById("time").value;
    const amount = document.getElementById("amount").value;

    const resultDiv = document.getElementById("result");
    resultDiv.innerHTML = `<p class="loading">Thinking<span class="dots">...</span></p>`;

    try {
      // Call backend API
      const response = await fetch("http://127.0.0.1:5000/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          time: parseFloat(time),
          amount: parseFloat(amount),
          model: "rf", // or "log" if you want logistic regression
        }),
      });

      const data = await response.json();

      if (data.error) {
        resultDiv.innerHTML = `<p style="color:red;">Error: ${data.error}</p>`;
        return;
      }

      // Prediction
      const isFraud = data.prediction === 1 ? "🚨 Fraudulent" : "✅ Normal";

      // Probability
      const prob = data.probability; // already in percentage

      // Determine color based on probability
      let color = "";
      if (prob < 30) color = "green";
      else if (prob < 70) color = "yellow";
      else color = "red";

      // Progress bar HTML
      const progressHTML = `
        <div class="progress-title">Probability of Fraud (%)</div>
        <div class="progress-bar">
          <div class="progress-fill" style="width:0%; background:${color};">0%</div>
        </div>
      `;

      // Display result and progress bar
      resultDiv.innerHTML = `
        <p><strong>Prediction:</strong> <span style="color:${color};">${isFraud}</span></p>
        ${progressHTML}
      `;

      // Animate progress bar
      const fill = resultDiv.querySelector(".progress-fill");
      setTimeout(() => {
        fill.style.width = `${prob}%`;
        fill.textContent = `${prob}%`;
      }, 100); // slight delay to trigger transition
    } catch (err) {
      resultDiv.innerHTML = `<p style="color:red;">Error: ${err.message}</p>`;
    }
  });
