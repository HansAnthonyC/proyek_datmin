document.addEventListener('DOMContentLoaded', function () {
    const form = document.getElementById('cluster-form');
    if (form) {
        form.addEventListener('submit', function (event) {
            event.preventDefault();
            const clusterMethod = document.getElementById('cluster-method').value;
            document.getElementById('results').innerHTML = '<p></p>';

            fetch('http://127.0.0.1:5001/visualize', {
                method: 'POST',
                body: new URLSearchParams({ cluster_method: clusterMethod }),
                headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
            })
                .then(response => {
                    if (!response.ok) {
                        throw new Error("Failed to fetch clustering data");
                    }
                    return response.json();
                })
                .then(data => {
                    console.log('Received data:', data); // Debugging data
                    if (!data.clusters || !Array.isArray(data.clusters)) {
                        throw new Error("Invalid data format received");
                    }
                    createScatterPlot(data.clusters);
                    createBarChart(data.clusters);
                })
                .catch(error => {
                    console.error('Error fetching or processing data:', error);
                    document.getElementById('results').innerHTML = `<p>Error: ${error.message}</p>`;
                });

            // Load dendrogram jika metode hierarchical dipilih
            if (clusterMethod === 'hierarchical') {
                fetch('http://127.0.0.1:5001/get_dendrogram')
    .then(response => {
        if (!response.ok) {
            throw new Error("Failed to fetch dendrogram image");
        }
        return response.blob();
    })
    .then(blob => {
        const url = URL.createObjectURL(blob);
        const dendrogramImage = document.getElementById('dendrogram-image');
        if (dendrogramImage) {  // Cek jika elemen ada
            dendrogramImage.src = url;
        } else {
            console.error('Element with ID dendrogram-image not found.');
        }
    })
    .catch(error => {
        console.error('Error loading dendrogram image:', error);
        const dendrogramElement = document.getElementById('dendrogram');
        if (dendrogramElement) {
            dendrogramElement.innerHTML = `<p>Error loading dendrogram.</p>`;
        }
    });
            }
        });
    }

    if (document.getElementById('scatter-plot')) {
        fetch('http://127.0.0.1:5001/visualize', {
            method: 'POST',
            body: new URLSearchParams({
                cluster_method: 'kmeans',
                n_clusters: 3,
            }),
            headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
        })
            .then(response => response.json())
            .then(data => {
                if (data.clusters) {
                    createScatterPlot(data.clusters);
                    createBarChart(data.clusters);
                } else {
                    console.error('No clusters found in response');
                }
            })
            .catch(error => console.error('Error fetching cluster data:', error));
    }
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

function createScatterPlot(data) {
    const clusters = [...new Set(data.map(d => d.Cluster))];
    const traces = clusters.map(cluster => {
        const clusterData = data.filter(d => d.Cluster === cluster);
        return {
            x: clusterData.map(d => d.Income),
            y: clusterData.map(d => d.MntWines),
            mode: 'markers',
            type: 'scatter',
            name: `Cluster ${cluster}`,
        };
    });

    const layout = {
        title: 'Customer Segmentation: Scatter Plot',
        xaxis: { title: 'Income' },
        yaxis: { title: 'Mnt Wines' },
    };

    Plotly.newPlot('scatter-plot', traces, layout);
}

function createBarChart(data) {
    const clusterCounts = data.reduce((acc, d) => {
        acc[d.Cluster] = (acc[d.Cluster] || 0) + 1;
        return acc;
    }, {});

    const x = Object.keys(clusterCounts);
    const y = Object.values(clusterCounts);

    const trace = {
        x: x,
        y: y,
        type: 'bar',
        text: y.map(count => `${count} Customers`),
        textposition: 'auto',
    };

    const layout = {
        title: 'Cluster Distribution',
        xaxis: { title: 'Cluster' },
        yaxis: { title: 'Count' },
    };

    Plotly.newPlot('bar-chart', [trace], layout);
}
