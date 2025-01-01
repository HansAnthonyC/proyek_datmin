// Anda bisa menambahkan kode ini untuk visualisasi interaktif menggunakan Plotly atau chart.js jika diperlukan
// Misalnya, menggunakan Plotly untuk membuat grafik interaktif

function plotClusterData(data) {
    const trace1 = {
        x: data.x_values,
        y: data.y_values,
        mode: 'markers',
        type: 'scatter'
    };

    const layout = {
        title: 'Cluster Visualization',
        xaxis: { title: 'Feature 1' },
        yaxis: { title: 'Feature 2' }
    };

    Plotly.newPlot('cluster-plot', [trace1], layout);
}
