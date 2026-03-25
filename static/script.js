async function addUser() {
    const name = document.getElementById("name").value;
    const email = document.getElementById("email").value;

    await fetch("/add", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ name, email })
    });

    alert("User added!");
    loadUsers();
}

async function loadUsers() {
    const res = await fetch("/get");
    const data = await res.json();

    const list = document.getElementById("userList");
    list.innerHTML = "";

    data.forEach(user => {
        const li = document.createElement("li");
        li.textContent = user.name + " - " + user.email;
        list.appendChild(li);
    });
}

// Load users on page load
window.onload = loadUsers;