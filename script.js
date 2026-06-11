// Login validation
// Username: Ifedayo, Password: Ify

var form = document.getElementById("myForm");
var msgBox = document.getElementById("msg");

// correct details
var correctUser = "Ifedayo";
var correctPass = "Ify";

// when form is submitted
form.addEventListener("submit", function(event) {
    event.preventDefault();  // stop page refresh
    
    var username = document.getElementById("user").value;
    var password = document.getElementById("pass").value;
    
    // check if empty
    if (username == "") {
        msgBox.innerHTML = "Please enter username";
        msgBox.style.color = "red";
        return;
    }
    
    if (password == "") {
        msgBox.innerHTML = "Please enter password";
        msgBox.style.color = "red";
        return;
    }
    
    // check if correct
    if (username == correctUser && password == correctPass) {
        msgBox.innerHTML = "Welcome " + username + "! Login successful.";
        msgBox.style.color = "green";
    } else {
        msgBox.innerHTML = "Wrong username or password. Use Ifedayo / Ify";
        msgBox.style.color = "red";
    }
});

// reset button
var resetBtn = document.getElementById("resetBtn");
resetBtn.addEventListener("click", function() {
    document.getElementById("user").value = "";
    document.getElementById("pass").value = "";
    msgBox.innerHTML = "";
});