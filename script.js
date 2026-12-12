function sleep(ms) {
  return new Promise(resolve => setTimeout(resolve, ms));
}
document.addEventListener("DOMContentLoaded", function() {
  var cssFile = document.createElement("link");
  cssFile.rel = "stylesheet";
  cssFile.type = "text/css";
  cssFile.onload = function() {
    sleep(250).then (() => {document.getElementById("gen").style.opacity = "1";});
    sleep(1000).then (() => {document.getElementById("rbx").style.opacity = "1";});
    sleep(2000).then (() => {document.getElementById("a").style.opacity = "1";});
  };
  cssFile.href = "oldstyle.css";
  document.head.appendChild(cssFile);
});