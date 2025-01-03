function plotClusterData(data) {
    const clusterDescriptions = data.map(row => row["Cluster Description"]);
    const incomes = data.map(row => row["Income"]);
    const spends = data.map(row => row["MntWines"]);

    const trace = {
        x: incomes,
        y: spends,
        mode: 'markers',
        marker: {
            size: 10,
            color: clusterDescriptions,
            colorscale: 'Viridis',
        },
        text: clusterDescriptions,
        type: 'scatter'
    };

    const layout = {
        title: 'Customer Segmentation',
        xaxis: { title: 'Income' },
        yaxis: { title: 'Spending on Wines' },
        width: 800, // Lebar grafik
        height: 600, // Tinggi grafik
        margin: {
            l: 50, // Margin kiri
            r: 50, // Margin kanan
            t: 50, // Margin atas
            b: 50  // Margin bawah
        }
    };

    Plotly.newPlot('results', [trace], layout);
}
