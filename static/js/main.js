document.addEventListener("DOMContentLoaded", function () {
  const nav = document.querySelector(".navbar");
  window.addEventListener("scroll", () => {
    if (nav) nav.classList.toggle("scrolled", window.scrollY > 30);
  });
});
