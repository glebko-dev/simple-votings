"use strict";

let votingRadio = document.getElementById("voting-radio");
let userRadio = document.getElementById("user-radio");

let votingsSec = document.getElementById("votings");
let usersSec = document.getElementById("users");

votingRadio.addEventListener("change", function() {
    console.log(votingRadio.checked);

    if (votingRadio.checked) {
        votingsSec.style.display = "block";
        usersSec.style.display = "none";
    }

    else {
        votingsSec.style.display = "none";
        usersSec.style.display = "block";
    }
});

userRadio.addEventListener("change", function() {
    console.log(userRadio.checked);

    if (userRadio.checked) {
        votingsSec.style.display = "none";
        usersSec.style.display = "block";
    }

    else {
        votingsSec.style.display = "block";
        usersSec.style.display = "none";
    }
});
