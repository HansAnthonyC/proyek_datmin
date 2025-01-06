document.getElementById('cluster-form').addEventListener('submit', function (event) {
    event.preventDefault();
    let clusterMethod = document.getElementById('cluster-method').value;
    document.getElementById('results').innerHTML = '<p>Loading...</p>';

    fetch('http://127.0.0.1:5001/segment', {
        method: 'POST',
        body: new URLSearchParams({ cluster_method: clusterMethod }),
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' }
    })
        .then(response => response.json())
        .then(data => {
            console.log("API response received:", data); // Debug API response
            if (data.error) {
                document.getElementById('results').innerHTML = `<p>Error: ${data.error}</p>`;
                return;
            }
            if (data.table_data) {
                console.log("Data table received:", data.table_data); // Debug table data
                createTable(data.table_data);
            }
        })
        .catch(error => {
            console.error("Error:", error);
            document.getElementById('results').innerHTML = `<p>Error: ${error.message}</p>`;
        });

    // Fetch summary data
fetch('http://127.0.0.1:5001/cluster_summary', {
    method: 'GET',
    headers: { 'Content-Type': 'application/json' },
})
    .then((response) => response.json())
    .then((data) => {
        const summaryTable = document.getElementById('summary-table');
        summaryTable.innerHTML = ''; // Clear existing rows

        if (data.table_summary) {
            data.table_summary.forEach((row) => {
                const tr = document.createElement('tr');
                tr.innerHTML = `
                    <td>${row.Cluster}</td>
                    <td>${row.Description}</td>
                    <td>${row.Count}</td>
                `;
                summaryTable.appendChild(tr);
            });
        } else {
            summaryTable.innerHTML = '<tr><td colspan="3">No data available</td></tr>';
        }
    })
    .catch((error) => {
        console.error('Error fetching clustering data:', error);
        document.getElementById('summary-table').innerHTML = '<tr><td colspan="3">Error loading data</td></tr>';
    });

});

function createTable(data) {
    console.log("Data received for table:", data); // Debugging

    if (!data || data.length === 0) {
        document.getElementById('results').innerHTML = '<p>No data to display.</p>';
        return;
    }

    // Tentukan urutan kolom
    const columns = ['Year_Birth', 'Income', 'MntWines', 'MntFruits', 'Cluster', 'Cluster Description'];

    let tableHTML = '<table class="table table-striped">';
    tableHTML += '<thead><tr>';
    columns.forEach(col => {
        tableHTML += `<th>${col.replace('_', ' ')}</th>`;
    });
    tableHTML += '</tr></thead><tbody>';

    data.forEach(row => {
        console.log("Processing row:", row); // Debugging per row
        tableHTML += '<tr>';
        columns.forEach(col => {
            let value = row[col] || 'N/A'; // Fallback untuk kolom yang hilang
            tableHTML += `<td>${value}</td>`;
        });
        tableHTML += '</tr>';
    });
    tableHTML += '</tbody></table>';

    document.getElementById('results').innerHTML = tableHTML;
}
