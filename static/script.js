async function loadCoffees() {

    const response = await fetch("/coffees");
    const coffees = await response.json();

    const container =
        document.getElementById("coffeeList");

    container.innerHTML = "";

    coffees.forEach(coffee => {

        container.innerHTML += `
            <div class="card">
                <h2>${coffee[1]}</h2>
                <p>Votes: ${coffee[2]}</p>

                <button onclick="vote(${coffee[0]})">
                    Vote 👍
                </button>
            </div>
        `;
    });
}

async function vote(id){

    await fetch(`/vote/${id}`,{
        method:"POST"
    });

    loadCoffees();
}

loadCoffees();