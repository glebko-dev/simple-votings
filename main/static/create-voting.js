"use strict";

let titleInput = document.getElementById("title-input");
let labelInput = document.getElementById("label-input");

let optionInput = document.getElementById("optionInput");
let sendButton = document.getElementById("sendButton");

let optionsSec = document.getElementById("options_section");

let addOption = document.getElementById("addOption");
let delOption = document.getElementById("delOption");

let options = [];

let optionsCnt = 0;

// const csrftoken = getCookie("csrftoken");

addOption.addEventListener("click", function() {
    options.push(optionInput.value);

    let optionDiv = document.createElement("div");
    let option = document.createElement("input");

    option.type = "checkbox";
    option.name = "options";
    option.value = `${optionsCnt}`;

    optionDiv.appendChild(option);
    optionDiv.innerHTML += `${optionInput.value}`;
    optionDiv.appendChild(document.createElement("br"));

    optionsSec.appendChild(optionDiv);

    optionInput.value = "";

    optionsCnt++;
});

delOption.addEventListener("click", function() {
    options.pop();

    optionsSec.removeChild(optionsSec.lastChild);

    optionsCnt--;
});

sendButton.addEventListener("click", function() {
    let xhr = new XMLHttpRequest();

    const cookieParsed = document.cookie.split("; ");
    
    let csrftoken;

    for (let i = 0; i < cookieParsed.length; i++) {
        if (cookieParsed[i].includes("csrftoken")) {
            csrftoken = cookieParsed[i].slice(10);

            break;
        }
    }

    xhr.open("post", "/create-voting", true);

    xhr.setRequestHeader("X-CSRFToken", csrftoken);
    xhr.setRequestHeader("Content-Type", "application/json");

    xhr.onload = function() {
        if (xhr.status == 200)
            console.log("OK");
    }

    const data = JSON.stringify({"name": titleInput.value, "desc": labelInput.value, "options": options});

    xhr.send(data);
});