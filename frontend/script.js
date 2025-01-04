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
            if (data.error) {
                document.getElementById('results').innerHTML = `<p>Error: ${data.error}</p>`;
                return;
            }
            if (data.table_data) {
                createTable(data.table_data);
            }
        })
        .catch(error => {
            console.error("Error:", error);
            document.getElementById('results').innerHTML = `<p>Error: ${error.message}</p>`;
        });
 });
 function runClustering() {
    event.preventDefault(); // Mencegah halaman berpindah
    const clusterMethod = document.getElementById('cluster-method').value;
    document.getElementById('results').innerHTML = '<p>Loading...</p>';
    fetch('http://127.0.0.1:5000/segment', {
        method: 'POST',
        body: new URLSearchParams({ cluster_method: clusterMethod }),
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    })
        .then((response) => response.json())
        .then((data) => {
            if (data.error) {
                document.getElementById('results').innerHTML = `<p>Error: ${data.error}</p>`;
                return;
            }
            if (data.table_data) {
                createTable(data.table_data);
            }
        })
        .catch((error) => {
            console.error('Error:', error);
            document.getElementById('results').innerHTML = `<p>Error: ${error.message}</p>`;
        });
 }
 function runClustering() {
    const method = document.getElementById('cluster-method').value;
    // Simpan metode clustering yang dipilih di localStorage
    localStorage.setItem('clusterMethod', method);
    // Arahkan ke halaman hasil
    window.location.href = 'results.html';
 }
 
 
 
 
 // // ubah dulu clusterMethod nya --------------------
 // function runClassification() {
 //     const method = document.getElementById('cluster-method').value;
 //     // Simpan metode Classification yang dipilih di localStorage
 //     localStorage.setItem('clusterMethod', method);
 //     // Arahkan ke halaman hasil
 //     window.location.href = 'results.html';
 // }
 // // ubah dulu clusterMethod nya --------------------
 
 
 function fetchDendrogram() {
    document.getElementById('results').innerHTML = '<p>Generating dendrogram...</p>';
    fetch('http://127.0.0.1:5000/dendrogram', { method: 'POST' })
        .then(response => response.blob())
        .then(blob => {
            const url = URL.createObjectURL(blob);
            const img = `<img src="${url}" alt="Dendrogram" style="max-width:100%; margin-top:20px;">`;
            document.getElementById('results').innerHTML = img;
        })
        .catch(error => {
            console.error("Error:", error);
            document.getElementById('results').innerHTML = `<p>Error: ${error.message}</p>`;
        });
 }
 function createTable(data) {
    if (!data || data.length === 0) {
        document.getElementById('results').innerHTML = '<p>No data to display.</p>';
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
            if (value === null || value === undefined || value === "NaN") {
                value = "N/A";
            }
            tableHTML += `<td>${value}</td>`;
        });
        tableHTML += '</tr>';
    });
    tableHTML += '</tbody></table>';
    document.getElementById('results').innerHTML = tableHTML;
 } 