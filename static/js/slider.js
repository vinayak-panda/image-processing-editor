const slider = document.getElementById("slider");

const afterContainer = document.querySelector(".image-after-container");

slider.addEventListener("input", function(){

let value = slider.value;

afterContainer.style.width = value + "%";

});