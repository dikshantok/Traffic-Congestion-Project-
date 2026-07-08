// // ============================================
// // HOURLY TRAFFIC DATA (24-HOUR PATTERN)
// // ============================================
// const hourlyData = {
//     labels: [
//         '12 AM', '1 AM', '2 AM', '3 AM', '4 AM', '5 AM', 
//         '6 AM', '7 AM', '8 AM', '9 AM', '10 AM', '11 AM',
//         '12 PM', '1 PM', '2 PM', '3 PM', '4 PM', '5 PM', 
//         '6 PM', '7 PM', '8 PM', '9 PM', '10 PM', '11 PM'
//     ],
//     datasets: [{
//         label: 'Average Traffic Volume',
//         data: [
//             800, 700, 650, 600, 650, 900,      // 12AM - 5AM (Night)
//             1800, 4200, 4800, 4000, 3500, 3200, // 6AM - 11AM (Morning Rush)
//             3400, 3600, 3800, 4200,             // 12PM - 3PM (Afternoon)
//             4900, 5200, 5000, 4000,             // 4PM - 7PM (Evening Rush)
//             3000, 2200, 1500, 1000              // 8PM - 11PM (Evening)
//         ],
//         backgroundColor: 'rgba(102, 126, 234, 0.2)',
//         borderColor: 'rgba(102, 126, 234, 1)',
//         borderWidth: 3,
//         fill: true,
//         tension: 0.4,
//         pointRadius: 4,
//         pointHoverRadius: 8,
//         pointBackgroundColor: 'rgba(102, 126, 234, 1)',
//         pointBorderColor: '#fff',
//         pointBorderWidth: 2,
//         pointHoverBackgroundColor: 'rgba(118, 75, 162, 1)',
//         pointHoverBorderColor: '#fff',
//         pointHoverBorderWidth: 3
//     }]
// };

// // ============================================
// // CHART CONFIGURATION
// // ============================================
// const ctx = document.getElementById('trafficChart').getContext('2d');
// const trafficChart = new Chart(ctx, {
//     type: 'line',
//     data: hourlyData,
//     options: {
//         responsive: true,
//         maintainAspectRatio: true,
//         interaction: {
//             mode: 'index',
//             intersect: false,
//         },
//         plugins: {
//             legend: {
//                 display: true,
//                 position: 'top',
//                 labels: {
//                     font: {
//                         size: 14,
//                         weight: 'bold',
//                         family: "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif"
//                     },
//                     color: '#333',
//                     padding: 15,
//                     usePointStyle: true
//                 }
//             },
//             title: {
//                 display: true,
//                 text: 'Typical Daily Traffic Pattern (24-Hour)',
//                 font: {
//                     size: 18,
//                     weight: 'bold',
//                     family: "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif"
//                 },
//                 color: '#333',
//                 padding: {
//                     top: 10,
//                     bottom: 20
//                 }
//             },
//             tooltip: {
//                 enabled: true,
//                 backgroundColor: 'rgba(0, 0, 0, 0.8)',
//                 titleFont: {
//                     size: 14,
//                     weight: 'bold'
//                 },
//                 bodyFont: {
//                     size: 13
//                 },
//                 padding: 12,
//                 cornerRadius: 8,
//                 displayColors: true,
//                 callbacks: {
//                     label: function(context) {
//                         return ' Traffic: ' + context.parsed.y.toLocaleString() + ' vehicles/hour';
//                     },
//                     afterLabel: function(context) {
//                         const value = context.parsed.y;
//                         let level = '';
//                         if (value < 2000) level = '🟢 Low Congestion';
//                         else if (value < 4000) level = '🟡 Medium Congestion';
//                         else level = '🔴 High Congestion';
//                         return level;
//                     }
//                 }
//             }
//         },
//         scales: {
//             y: {
//                 beginAtZero: true,
//                 title: {
//                     display: true,
//                     text: 'Vehicles per Hour',
//                     font: {
//                         size: 14,
//                         weight: 'bold'
//                     },
//                     color: '#555'
//                 },
//                 grid: {
//                     color: 'rgba(0, 0, 0, 0.05)',
//                     lineWidth: 1
//                 },
//                 ticks: {
//                     font: {
//                         size: 12
//                     },
//                     color: '#666',
//                     callback: function(value) {
//                         return value.toLocaleString();
//                     }
//                 }
//             },
//             x: {
//                 title: {
//                     display: true,
//                     text: 'Hour of Day (12-Hour Format with AM/PM)',
//                     font: {
//                         size: 14,
//                         weight: 'bold'
//                     },
//                     color: '#555'
//                 },
//                 grid: {
//                     display: false
//                 },
//                 ticks: {
//                     font: {
//                         size: 11
//                     },
//                     color: '#666',
//                     maxRotation: 45,
//                     minRotation: 45
//                 }
//             }
//         },
//         animation: {
//             duration: 1500,
//             easing: 'easeInOutQuart'
//         }
//     }
// });

// // ============================================
// // UPDATE CHART WITH PREDICTION (OPTIONAL)
// // ============================================
// function updateChartWithPrediction(hour, predictedTraffic) {
//     // Convert 24-hour to 12-hour format
//     const hour12 = hour % 12 || 12;
//     const ampm = hour >= 12 ? 'PM' : 'AM';
//     const hourLabel = `${hour12} ${ampm}`;
    
//     // Find index in chart
//     const index = trafficChart.data.labels.indexOf(hourLabel);
    
//     if (index !== -1) {
//         // Highlight the predicted hour
//         trafficChart.data.datasets[0].pointRadius = trafficChart.data.datasets[0].pointRadius.map((r, i) => 
//             i === index ? 8 : 4
//         );
//         trafficChart.data.datasets[0].pointBackgroundColor = trafficChart.data.datasets[0].pointBackgroundColor.map((c, i) => 
//             i === index ? 'rgba(220, 53, 69, 1)' : 'rgba(102, 126, 234, 1)'
//         );
        
//         trafficChart.update();
//     }
// }

// // ============================================
// // CHART ANIMATION ON SCROLL (OPTIONAL)
// // ============================================
// function animateChartOnScroll() {
//     const chartElement = document.getElementById('trafficChart');
//     const observer = new IntersectionObserver((entries) => {
//         entries.forEach(entry => {
//             if (entry.isIntersecting) {
//                 trafficChart.update('active');
//             }
//         });
//     }, { threshold: 0.5 });
    
//     observer.observe(chartElement);
// }

// // ============================================
// // INITIALIZE CHART FEATURES
// // ============================================
// window.addEventListener('DOMContentLoaded', () => {
//     animateChartOnScroll();
//     console.log('📊 Traffic Chart Initialized');
// });

// // ============================================
// // EXPORT CHART AS IMAGE (OPTIONAL FEATURE)
// // ============================================
// function downloadChart() {
//     const link = document.createElement('a');
//     link.download = 'traffic_pattern.png';
//     link.href = trafficChart.toBase64Image();
//     link.click();
// }

// // ============================================
// // WEEKDAY VS WEEKEND COMPARISON (OPTIONAL)
// // ============================================
// function showWeekendComparison() {
//     const weekendData = [
//         600, 550, 500, 480, 500, 700,      // Lower night traffic
//         1200, 2000, 2500, 2800, 3000, 3200, // Lower morning rush
//         3500, 3800, 4000, 4200,             // Higher afternoon
//         4000, 3800, 3500, 3000,             // Lower evening rush
//         2500, 2000, 1200, 800               // Evening
//     ];
    
//     // Add weekend dataset
//     trafficChart.data.datasets.push({
//         label: 'Weekend Traffic',
//         data: weekendData,
//         backgroundColor: 'rgba(255, 159, 64, 0.2)',
//         borderColor: 'rgba(255, 159, 64, 1)',
//         borderWidth: 2,
//         fill: true,
//         tension: 0.4,
//         pointRadius: 3
//     });
    
//     trafficChart.update();
// }

// ===============================
// WAIT UNTIL PAGE LOADS
// ===============================
// window.addEventListener("DOMContentLoaded", () => {

//     const canvas = document.getElementById("trafficChart");

//     // Safety check
//     if (!canvas) {
//         console.warn("trafficChart canvas not found");
//         return;
//     }

//     const ctx = canvas.getContext("2d");

//     // ===============================
//     // BASE TRAFFIC DATA (24 HOURS)
//     // ===============================
//     const hourlyLabels = [
//         "12 AM","1 AM","2 AM","3 AM","4 AM","5 AM",
//         "6 AM","7 AM","8 AM","9 AM","10 AM","11 AM",
//         "12 PM","1 PM","2 PM","3 PM","4 PM","5 PM",
//         "6 PM","7 PM","8 PM","9 PM","10 PM","11 PM"
//     ];

//     const hourlyTraffic = [
//         800,700,650,600,650,900,
//         1800,4200,4800,4000,3500,3200,
//         3400,3600,3800,4200,
//         4900,5200,5000,4000,
//         3000,2200,1500,1000
//     ];

//     // ===============================
//     // CREATE CHART
//     // ===============================
//     window.trafficChart = new Chart(ctx, {
//         type: "line",
//         data: {
//             labels: hourlyLabels,
//             datasets: [{
//                 label: "Average Traffic Volume",
//                 data: hourlyTraffic,
//                 borderColor: "#667eea",
//                 backgroundColor: "rgba(102,126,234,0.2)",
//                 borderWidth: 3,
//                 fill: true,
//                 tension: 0.4,
//                 pointRadius: 4
//             }]
//         },
//         options: {
//             responsive: true,
//             plugins: {
//                 title: {
//                     display: true,
//                     text: "Typical Daily Traffic Pattern (24 Hours)"
//                 },
//                 tooltip: {
//                     callbacks: {
//                         label: function (context) {
//                             return context.parsed.y + " vehicles/hour";
//                         }
//                     }
//                 }
//             },
//             scales: {
//                 y: {
//                     beginAtZero: true,
//                     title: {
//                         display: true,
//                         text: "Vehicles per Hour"
//                     }
//                 },
//                 x: {
//                     title: {
//                         display: true,
//                         text: "Hour of Day"
//                     }
//                 }
//             }
//         }
//     });

//     console.log("📊 Traffic chart loaded successfully");
// });


// // ===============================
// // OPTIONAL: UPDATE CHART FROM PREDICTION
// // (call this from main.js if needed)
// // ===============================
// function highlightPredictedHour(hour24, predictedTraffic) {
//     if (!window.trafficChart) return;

//     const index = hour24; // 0–23

//     window.trafficChart.data.datasets[0].pointRadius =
//         window.trafficChart.data.datasets[0].data.map((_, i) =>
//             i === index ? 8 : 4
//         );

//     window.trafficChart.update();
// }


// ===============================
// WAIT UNTIL PAGE LOADS
// ===============================
window.addEventListener("DOMContentLoaded", () => {

    const canvas = document.getElementById("trafficChart");

    if (!canvas) {
        console.warn("⚠️ trafficChart canvas not found");
        return;
    }

    const ctx = canvas.getContext("2d");

    // Hourly traffic data
    const hourlyLabels = [
        "12 AM", "1 AM", "2 AM", "3 AM", "4 AM", "5 AM",
        "6 AM", "7 AM", "8 AM", "9 AM", "10 AM", "11 AM",
        "12 PM", "1 PM", "2 PM", "3 PM", "4 PM", "5 PM",
        "6 PM", "7 PM", "8 PM", "9 PM", "10 PM", "11 PM"
    ];

    const hourlyTraffic = [
        800, 700, 650, 600, 650, 900,
        1800, 4200, 4800, 4000, 3500, 3200,
        3400, 3600, 3800, 4200,
        4900, 5200, 5000, 4000,
        3000, 2200, 1500, 1000
    ];

    // Create chart
    window.trafficChart = new Chart(ctx, {
        type: "line",
        data: {
            labels: hourlyLabels,
            datasets: [{
                label: "Average Traffic Volume",
                data: hourlyTraffic,
                borderColor: "#2563eb",
                backgroundColor: "rgba(37, 99, 235, 0.1)",
                borderWidth: 3,
                fill: true,
                tension: 0.4,
                pointRadius: 5,
                pointHoverRadius: 7,
                pointBackgroundColor: "#2563eb",
                pointBorderColor: "#fff",
                pointBorderWidth: 2
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                title: {
                    display: true,
                    text: "Typical Daily Traffic Pattern (24 Hours)",
                    font: {
                        size: 16,
                        weight: "bold"
                    }
                },
                legend: {
                    display: true,
                    position: "top"
                },
                tooltip: {
                    backgroundColor: "rgba(0, 0, 0, 0.8)",
                    padding: 12,
                    titleFont: {
                        size: 14,
                        weight: "bold"
                    },
                    bodyFont: {
                        size: 13
                    },
                    callbacks: {
                        label: function (context) {
                            return " " + context.parsed.y.toLocaleString() + " vehicles/hour";
                        }
                    }
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    title: {
                        display: true,
                        text: "Vehicles per Hour",
                        font: {
                            size: 14,
                            weight: "bold"
                        }
                    },
                    ticks: {
                        callback: function(value) {
                            return value.toLocaleString();
                        }
                    }
                },
                x: {
                    title: {
                        display: true,
                        text: "Hour of Day",
                        font: {
                            size: 14,
                            weight: "bold"
                        }
                    }
                }
            }
        }
    });

    console.log("📊 Traffic chart initialized");
});