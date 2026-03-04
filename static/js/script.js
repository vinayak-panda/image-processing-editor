const dropArea = document.getElementById("drop-area");
const fileInput = document.getElementById("fileInput");

dropArea.addEventListener("dragover", (e) => {
e.preventDefault();
dropArea.classList.add("highlight");
});

dropArea.addEventListener("dragleave", () => {
dropArea.classList.remove("highlight");
});

dropArea.addEventListener("drop", (e) => {

e.preventDefault();
dropArea.classList.remove("highlight");

const files = e.dataTransfer.files;

fileInput.files = files;

});