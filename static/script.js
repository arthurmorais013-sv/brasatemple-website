const buttons = document.querySelectorAll(".filters button");
const events = document.querySelectorAll("#events article");

buttons.forEach(function(button) {
    button.addEventListener("click", function () {
        const filter = button.dataset.filter;

        buttons.forEach(function (b) {
            b.classList.toggle("active", b === button);
        });

        events.forEach(function (event) {
            event.hidden = !(filter === "all" || event.dataset.type === filter);
        });
    });
});