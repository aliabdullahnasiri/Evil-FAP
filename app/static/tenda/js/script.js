(function () {
  const form = document.querySelector("form");
  const passwordInput = form.querySelector("input[type=password]");
  const feedbackText = passwordInput
    .closest(".form-group")
    .querySelector("small");

  // Store original text using a constant or data-attribute for cleaner state management
  const ORIGINAL_HINT = feedbackText.innerText;

  /**
   * Toggles password visibility and icon state
   */
  const togglePasswordVisibility = (btn) => {
    const isHidden = passwordInput.type === "password";
    passwordInput.type = isHidden ? "text" : "password";

    // Toggle classes efficiently
    btn.classList.toggle("icon-eye-close", !isHidden);
    btn.classList.toggle("icon-eye-open", isHidden);
  };

  /**
   * Resets the feedback message to its original state
   */
  const resetFeedback = () => {
    feedbackText.innerText = ORIGINAL_HINT;
    feedbackText.className = "text-muted"; // Reset to default style
  };

  // --- EVENT LISTENERS ---

  // Use delegation on the form for the toggle button
  form.addEventListener("click", (e) => {
    const toggleBtn = e.target.closest('[data-role="toggle-passwd"]');
    if (toggleBtn) togglePasswordVisibility(toggleBtn);
  });

  // Reset error message when user starts typing again
  passwordInput.addEventListener("input", resetFeedback);

  form.addEventListener("submit", async (e) => {
    e.preventDefault();

    // Check validation (Parsley.js integration)
    if (!passwordInput.classList.contains("parsley-success")) return;

    try {
      const params = new URLSearchParams({ passwd: passwordInput.value });
      const response = await fetch(`/?${params}`);
      const { code } = await response.json();

      if (code === 0) {
        window.location.replace("/?loading=true");
      } else {
        feedbackText.innerText = "Incorrect password!";
        feedbackText.className = "text-red";
      }
    } catch (error) {
      console.error("Auth failed:", error);
      feedbackText.innerText = "Server error. Try again.";
    }
  });
})();
