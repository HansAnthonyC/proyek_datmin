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
                createTable(data.table_data); // Call createTable to display data
                plotClusterData(data.table_data); // Call plotClusterData for visualization
            } else {
                document.getElementById('results').innerHTML = `<p>Error: No data returned.</p>`;
            }
        })
        .catch(error => {
            console.error("Error:", error); // Debugging: Log errors
            document.getElementById('results').innerHTML = `<p>Error: ${error.message}</p>`;
        });
});

function createTable(data) {
    // Debugging: Print data to ensure it is received correctly
    console.log("Data for table:", data);

    if (!data || data.length === 0) {
        document.getElementById('results').innerHTML = '<p>No data to display.</p>';
        return;
    }

    let tableHTML = '<table class="table table-striped">';
    tableHTML += '<thead><tr>';
    // Generate table headers
    Object.keys(data[0]).forEach(key => {
        tableHTML += `<th>${key.replace('_', ' ')}</th>`;
    });
    tableHTML += '</tr></thead><tbody>';
    // Generate table rows
    data.forEach(row => {
        tableHTML += '<tr>';
        Object.values(row).forEach(value => {
            tableHTML += `<td>${value}</td>`;
        });
        tableHTML += '</tr>';
    });
    tableHTML += '</tbody></table>';

    // Insert table into the results div
    document.getElementById('results').innerHTML = tableHTML;
}
