document.getElementById('cluster-form').addEventListener('submit', function (event) {
    event.preventDefault();

    let clusterMethod = document.getElementById('cluster-method').value;

    document.getElementById('results').innerHTML = '<p>Loading...</p>';

    fetch('http://127.0.0.1:5000/segment', {
        method: 'POST',
        body: new URLSearchParams({ cluster_method: clusterMethod }),
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' }
    })
        .then(response => response.json())
        .then(data => {
            console.log("Data received from backend:", data); // Debugging: Print data received
            if (data.table_data) {
                createTable(data.table_data); // Display data in table format
            } else {
                document.getElementById('results').innerHTML = `<p>Error: No data returned.</p>`;
            }
        })
        .catch(error => {
            console.error("Error fetching data:", error); // Debugging: Print error details
            document.getElementById('results').innerHTML = `<p>Error: ${error.message}</p>`;
        });
});
