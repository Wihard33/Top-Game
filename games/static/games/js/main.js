document.addEventListener("DOMContentLoaded", () => {
    const searchInput = document.getElementById("searchInput");
    const playerFilter = document.getElementById("playerFilter");
    const cards = document.querySelectorAll(".game-card");

    if (!searchInput || !playerFilter) return;

    function filterGames() {
        const query = searchInput.value.trim().toLowerCase();
        const players = playerFilter.value;

        cards.forEach((card) => {
            const titleText = card.dataset.title || "";
            const minP = parseInt(card.dataset.min, 10);
            const maxP = parseInt(card.dataset.max, 10);

            const matchesQuery = titleText.includes(query);
            let matchesPlayers = true;

            if (players !== "all") {
                const count = parseInt(players, 10);
                matchesPlayers = count >= minP && count <= maxP;
            }

            card.style.display = matchesQuery && matchesPlayers ? "flex" : "none";
        });
    }

    searchInput.addEventListener("input", filterGames);
    playerFilter.addEventListener("change", filterGames);
});