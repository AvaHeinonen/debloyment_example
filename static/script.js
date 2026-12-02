const button = document.querySelector("#change-title-button");
const title = document.querySelector("#page-title");

button.addEventListener("click", async () => {
    const response = await fetch("/api/title");

    if (!response.ok) {
        throw new Error("Could not load the new title.");
    }

    const data = await response.json();
    title.textContent = data.title;
});
