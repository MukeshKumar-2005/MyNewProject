document.addEventListener("DOMContentLoaded", function () {
  document.querySelectorAll("[data-background]").forEach(function (section) {
    const bg = section.getAttribute("data-background");
    section.style.backgroundImage = "url('" + bg + "')";
  });
});
