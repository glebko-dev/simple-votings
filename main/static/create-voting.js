"use strict";

let titleInput = document.getElementById("title-input");
let labelInput = document.getElementById("label-input");

let optionInput = document.getElementById("optionInput");
let sendButton = document.getElementById("sendButton");

let optionsSec = document.getElementById("options_section");
let chooseTypeSec = document.getElementById("chooseTypeSec");

let addOption = document.getElementById("addOption");
let delOption = document.getElementById("delOption");

let options = [];
let optionsCnt = 0;

let type;
let type_anon;

addOption.addEventListener("click", function() {
    if (optionsCnt == 0) {
        let radioChooseType = document.getElementsByName("type");

        type = Number(!radioChooseType[0].checked);
    }

    let anonChooseType = document.getElementsByName("type_anon");

    type_anon = Number(!anonChooseType[0].checked);

    let optionDiv = document.createElement("div");
    let option = document.createElement("input");

    option.name = "options";
    option.value = `${optionsCnt}`;
    option.type = "radio";
    
    if (type == 1)
        option.type = "checkbox";

    options.push(optionInput.value);

    optionDiv.appendChild(option);
    optionDiv.innerHTML += `${optionInput.value}`;
    optionDiv.appendChild(document.createElement("br"));

    optionsSec.appendChild(optionDiv);

    optionInput.value = "";

    if (optionsCnt == 0)
        chooseTypeSec.remove();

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

    console.log(type_anon);

    const data = JSON.stringify({"name": titleInput.value, "desc": labelInput.value, "type_anon": type_anon, "type": type, "options": options});

    xhr.send(data);
});
