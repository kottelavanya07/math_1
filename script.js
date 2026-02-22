// Load formulas from JSON and display them
fetch('/static/formulae.json')
    .then(response => response.json())
    .then(data => {
        let output = "<h2>Math Formulas</h2>";
        data.forEach(topic => {
            output += `<h3>${topic.title}</h3>`;
            topic.subtopics.forEach(sub => {
                output += `<p><b>${sub.title}</b>: ${sub.formula}</p>`;
            });
        });
        document.getElementById("output").innerHTML = output;
    })
    .catch(err => console.log("Error loading formulas:", err));