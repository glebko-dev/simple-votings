"use strict";

let arrows = document.querySelectorAll(".comments-arrow");
let commentsSections = document.querySelectorAll(".comments-section");

for (let i = 0; i < arrows.length; i++) {
    let arrow = arrows[i], commentsSection = commentsSections[i];

    arrow.addEventListener("click", function() {
        arrow.classList.toggle("comments-arrow-rotate");

        commentsSection.style.display = (commentsSection.style.display == "none") ? "block" : "none";
    });
}