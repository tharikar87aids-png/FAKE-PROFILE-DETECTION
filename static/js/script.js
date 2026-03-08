function validateForm(){

    let followers = document.getElementById("followers").value;
    let following = document.getElementById("following").value;
    let posts = document.getElementById("posts").value;

    if(followers=="" || following=="" || posts==""){
        alert("Please fill all fields");
        return false;
    }

    return true;
}