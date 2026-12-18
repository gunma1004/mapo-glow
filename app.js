document.addEventListener("DOMContentLoaded", () => {
  const areaButtons = document.querySelectorAll(".chip");
  const categoryButtons = document.querySelectorAll(".tab");
  const cards = Array.from(document.querySelectorAll("#cardGrid .card"));
  const searchInput = document.getElementById("searchInput");
  const clearSearchBtn = document.getElementById("clearSearchBtn");
  const resultCount = document.getElementById("resultCount");
  const emptyState = document.getElementById("emptyState");

  let selectedArea = "all";
  let selectedCategory = "all";

  function filterCards() {
    const query = searchInput.value.trim().toLowerCase();
    let visibleCount = 0;

    cards.forEach((card) => {
      const cardArea = card.dataset.area;
      const cardCategory = card.dataset.category;
      const text = card.textContent.toLowerCase();

      const matchArea = selectedArea === "all" || cardArea === selectedArea;
      const matchCategory = selectedCategory === "all" || cardCategory === selectedCategory;
      const matchQuery = !query || text.includes(query);

      const isVisible = matchArea && matchCategory && matchQuery;
      card.classList.toggle("hidden", !isVisible);
      if (isVisible) visibleCount += 1;
    });

    resultCount.textContent = `전체 ${visibleCount}개 콘텐츠`;
    emptyState.classList.toggle("hidden", visibleCount > 0);
  }

  areaButtons.forEach((btn) => {
    btn.addEventListener("click", () => {
      areaButtons.forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      selectedArea = btn.dataset.area;
      filterCards();
    });
  });

  categoryButtons.forEach((btn) => {
    btn.addEventListener("click", () => {
      categoryButtons.forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      selectedCategory = btn.dataset.category;
      filterCards();
    });
  });

  searchInput.addEventListener("input", filterCards);

  clearSearchBtn.addEventListener("click", () => {
    searchInput.value = "";
    selectedArea = "all";
    selectedCategory = "all";
    areaButtons.forEach((b) => b.classList.toggle("active", b.dataset.area === "all"));
    categoryButtons.forEach((b) => b.classList.toggle("active", b.dataset.category === "all"));
    filterCards();
  });
});