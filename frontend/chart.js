function createTable(data) {
    console.log("Creating table with data:", data); // Debugging: Log the data

    if (!data || data.length === 0) {
        document.getElementById('results').innerHTML = '<p>No data to display</p>';
        return;
    }

    let tableHTML = '<table class="table table-striped">';
    tableHTML += '<thead><tr>';
    Object.keys(data[0]).forEach(key => {
        tableHTML += `<th>${key.replace('_', ' ')}</th>`;
    });
    tableHTML += '</tr></thead><tbody>';
    data.forEach(row => {
        tableHTML += '<tr>';
        Object.values(row).forEach(value => {
            tableHTML += `<td>${value}</td>`;
        });
        tableHTML += '</tr>';
    });
    tableHTML += '</tbody></table>';

    document.getElementById('results').innerHTML = tableHTML;
}
