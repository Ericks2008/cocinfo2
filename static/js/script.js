
document.querySelectorAll('.activity-chart').forEach(canvas => {

        const values = JSON.parse(canvas.dataset.values);

        new Chart(canvas, {
            type: 'line',

            data: {
                labels: Array.from(
                    {length: values.length},
                    (_, i) => `Day ${i + 1}`
                ),
                datasets: [{
                    data: values,
                    borderColor: '#36a2eb',
                    borderWidth: 1.5,
                    pointRadius: 0,
                    pointHoverRadius: 3,
                    tension: 0,
                    fill: false
                }]
            },

            options: {
                responsive: false,
                animation: false,
                plugins: {
                    legend: { display: false },
                    tooltip: { enabled: true }
                },
                scales: {
                    x: { display: false },
                    y: { display: false }
                },
                elements: {
                    line: {
                        borderWidth: 1.5,
                        tension: 0.3
                    },
                    point: {
                        radius: 0
                    }
                },
                layout: {
                    padding: 3
                }
            }
        });

    });



