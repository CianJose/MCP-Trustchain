document.addEventListener("DOMContentLoaded", function(){

const analyzeBtn = document.getElementById("analyzeBtn");
const resultBox = document.getElementById("result");
const fileInput = document.getElementById("fileInput");

// BLOCK REFRESH
window.addEventListener("beforeunload", function (e) {
    e.preventDefault();
});

// Prevent file input refresh bug
fileInput.addEventListener("click", e => e.stopPropagation());
fileInput.addEventListener("change", e => e.preventDefault());

analyzeBtn.addEventListener("click", async function(e){

    e.preventDefault();

    const file = fileInput.files[0];

    if (!file){
        alert("Upload a JSON file first");
        return;
    }

    resultBox.innerHTML = "Analyzing...";

    const formData = new FormData();
    formData.append("file", file);

    try{
        const response = await fetch("http://127.0.0.1:8000/analyze",{
            method:"POST",
            body:formData
        });

        const data = await response.json();

        resultBox.innerHTML = `
        <h3>${data.tool_id}</h3>
        <p>Risk Score: ${data.risk_score}</p>
        <p>Severity: ${data.severity}</p>
        <p>Hash Status: ${data.hash_status}</p>
        <p>${data.hash}</p>
        `;

    }catch(err){
        resultBox.innerHTML = "Backend connection failed";
    }

});

});
