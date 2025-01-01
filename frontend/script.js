document.getElementById('cluster-form').addEventListener('submit', function(event) {
    event.preventDefault();

    let clusterMethod = document.getElementById('cluster-method').value;

    // Menampilkan loading state
    document.getElementById('results').innerHTML = '<p>Loading...</p>';

    fetch('http://127.0.0.1:5000/segment', {
        method: 'POST',
        body: new URLSearchParams({
            cluster_method: clusterMethod
        }),
        headers: {
            'Content-Type': 'application/x-www-form-urlencoded'
        }
    })
    .then(response => {
        if (!response.ok) {
            throw new Error(`HTTP error! Status: ${response.status}`);
        }
        return response.json();
    })
    .then(data => {
        // Menampilkan hasil clustering dalam format JSON
        document.getElementById('results').innerHTML = `<pre>${JSON.stringify(data, null, 2)}</pre>`;
    })
    .catch(error => {
        // Menampilkan error jika ada
        document.getElementById('results').innerHTML = `<p>Error: ${error.message}</p>`;
    });
});
