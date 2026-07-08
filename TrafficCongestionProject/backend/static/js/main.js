// // // ============================================
// // // CONFIGURATION
// // // ============================================
// // const API_URL = 'http://localhost:5000';

// // // ============================================
// // // FORM SUBMISSION HANDLER
// // // ============================================
// // document.getElementById('predictionForm').addEventListener('submit', async (e) => {
// //     e.preventDefault();
    
// //     // Get form values
// //     const dateTime = document.getElementById('dateTime').value;
// //     const temp = parseFloat(document.getElementById('temp').value);
// //     const weather = parseInt(document.getElementById('weather').value);
// //     const clouds = parseInt(document.getElementById('clouds').value);
    
// //     // Prepare data for API
// //     const data = {
// //         date_time: dateTime.replace('T', ' ') + ':00',
// //         temp_celsius: temp,
// //         weather_main_encoded: weather,
// //         clouds_all: clouds,
// //         bad_weather: weather >= 2 ? 1 : 0
// //     };
    
// //     // Show loading state
// //     const submitBtn = document.querySelector('.btn-predict');
// //     const originalText = submitBtn.textContent;
// //     submitBtn.textContent = '⏳ Predicting...';
// //     submitBtn.disabled = true;
    
// //     try {
// //         // Make API call
// //         const response = await fetch(`${API_URL}/predict`, {
// //             method: 'POST',
// //             headers: {
// //                 'Content-Type': 'application/json'
// //             },
// //             body: JSON.stringify(data)
// //         });
        
// //         if (!response.ok) {
// //             throw new Error('Backend not running or request failed!');
// //         }
        
// //         const result = await response.json();
// //         displayResults(result);
        
// //     } catch (error) {
// //         console.error('Error:', error);
// //         alert('❌ Error: Make sure backend is running!\n\nTo start backend:\n1. Open terminal\n2. Run: cd backend\n3. Run: python app.py');
// //     } finally {
// //         // Reset button
// //         submitBtn.textContent = originalText;
// //         submitBtn.disabled = false;
// //     }
// // });

// // // ============================================
// // // DISPLAY PREDICTION RESULTS
// // // ============================================
// // function displayResults(result) {
// //     // Show result card
// //     const resultCard = document.getElementById('resultCard');
// //     resultCard.style.display = 'block';
    
// //     // Update predicted traffic
// //     document.getElementById('predictedTraffic').textContent = 
// //         result.predicted_traffic.toLocaleString() + ' vehicles/hr';
    
// //     // Update congestion level
// //     document.getElementById('congestionLevel').textContent = result.congestion_level;
    
// //     // Update date/time with formatted version
// //     document.getElementById('predictionTime').textContent = formatDateTime(result.date_time);
    
// //     // Update model name
// //     document.getElementById('modelUsed').textContent = result.model;
    
// //     // Update congestion indicator with icon
// //     const indicator = document.getElementById('congestionIndicator');
// //     indicator.className = 'congestion-indicator ' + result.congestion_level.toLowerCase();
    
// //     if (result.congestion_level === 'Low') {
// //         indicator.textContent = `✅ ${result.congestion_level} Congestion - ${result.predicted_traffic.toLocaleString()} vehicles/hour`;
// //     } else if (result.congestion_level === 'Medium') {
// //         indicator.textContent = `⚠️ ${result.congestion_level} Congestion - ${result.predicted_traffic.toLocaleString()} vehicles/hour`;
// //     } else {
// //         indicator.textContent = `🚨 ${result.congestion_level} Congestion - ${result.predicted_traffic.toLocaleString()} vehicles/hour`;
// //     }
    
// //     // Smooth scroll to results
// //     resultCard.scrollIntoView({ 
// //         behavior: 'smooth', 
// //         block: 'nearest' 
// //     });
    
// //     // Add fade-in animation
// //     resultCard.style.animation = 'none';
// //     setTimeout(() => {
// //         resultCard.style.animation = 'fadeIn 0.5s ease-in';
// //     }, 10);
// // }

// // // ============================================
// // // FORMAT DATE TO 12-HOUR FORMAT
// // // ============================================
// // function formatDateTime(dateStr) {
// //     const date = new Date(dateStr);
    
// //     const options = {
// //         month: 'short',     // Jan, Feb, Mar
// //         day: 'numeric',     // 1, 2, 3
// //         year: 'numeric',    // 2024
// //         hour: 'numeric',    // 1-12
// //         minute: '2-digit',  // 00-59
// //         hour12: true        // AM/PM
// //     };
    
// //     return date.toLocaleString('en-US', options);
// // }

// // // ============================================
// // // SET CURRENT DATE/TIME AS DEFAULT
// // // ============================================
// // function setDefaultDateTime() {
// //     const now = new Date();
// //     // Format: YYYY-MM-DDTHH:MM
// //     const formattedDate = now.toISOString().slice(0, 16);
// //     document.getElementById('dateTime').value = formattedDate;
// // }

// // // ============================================
// // // LOAD MODEL INFO ON PAGE LOAD
// // // ============================================
// // async function loadModelInfo() {
// //     try {
// //         const response = await fetch(`${API_URL}/model-info`);
// //         if (response.ok) {
// //             const info = await response.json();
// //             console.log('Model Information:', info);
// //             console.log(`✅ Connected to ${info.best_model} (R² = ${info.r2_score.toFixed(4)})`);
// //         }
// //     } catch (error) {
// //         console.warn('Backend not yet running. Start it with: python backend/app.py');
// //     }
// // }

// // // ============================================
// // // INPUT VALIDATION
// // // ============================================
// // function setupValidation() {
// //     // Temperature validation
// //     const tempInput = document.getElementById('temp');
// //     tempInput.addEventListener('input', () => {
// //         const value = parseFloat(tempInput.value);
// //         if (value < -50 || value > 60) {
// //             tempInput.setCustomValidity('Temperature must be between -50°C and 60°C');
// //         } else {
// //             tempInput.setCustomValidity('');
// //         }
// //     });
    
// //     // Cloud coverage validation
// //     const cloudsInput = document.getElementById('clouds');
// //     cloudsInput.addEventListener('input', () => {
// //         const value = parseInt(cloudsInput.value);
// //         if (value < 0 || value > 100) {
// //             cloudsInput.setCustomValidity('Cloud coverage must be between 0% and 100%');
// //         } else {
// //             cloudsInput.setCustomValidity('');
// //         }
// //     });
// // }

// // // ============================================
// // // KEYBOARD SHORTCUTS
// // // ============================================
// // document.addEventListener('keydown', (e) => {
// //     // Ctrl + Enter to submit form
// //     if (e.ctrlKey && e.key === 'Enter') {
// //         document.getElementById('predictionForm').dispatchEvent(new Event('submit'));
// //     }
// // });

// // // ============================================
// // // INITIALIZE ON PAGE LOAD
// // // ============================================
// // window.addEventListener('DOMContentLoaded', () => {
// //     setDefaultDateTime();
// //     loadModelInfo();
// //     setupValidation();
// //     console.log('🚦 Traffic Prediction System Loaded');
// // });

// // // ============================================
// // // EXAMPLE PREDICTIONS (OPTIONAL)
// // // ============================================
// // function fillExampleData(example) {
// //     const examples = {
// //         rushHour: {
// //             temp: 20,
// //             weather: 0,
// //             clouds: 30,
// //             hour: 17
// //         },
// //         night: {
// //             temp: 12,
// //             weather: 0,
// //             clouds: 20,
// //             hour: 2
// //         },
// //         rainyDay: {
// //             temp: 15,
// //             weather: 2,
// //             clouds: 90,
// //             hour: 14
// //         }
// //     };
    
// //     if (examples[example]) {
// //         const data = examples[example];
// //         document.getElementById('temp').value = data.temp;
// //         document.getElementById('weather').value = data.weather;
// //         document.getElementById('clouds').value = data.clouds;
        
// //         // Set specific hour
// //         const now = new Date();
// //         now.setHours(data.hour, 0, 0, 0);
// //         document.getElementById('dateTime').value = now.toISOString().slice(0, 16);
// //     }
// // }


// // ===============================
// // FORM SUBMIT HANDLER
// // ===============================
// // ==================
// document.getElementById("predictionForm").addEventListener("submit", async function (e) {
//     e.preventDefault();

//     let dateTime = document.getElementById("dateTime").value;
//     dateTime = dateTime.replace("T", " ") + ":00";

//     const temp = Number(document.getElementById("temp").value);
//     const weather = document.getElementById("weather").value;
//     const clouds = Number(document.getElementById("clouds").value);

//     const payload = {
//         date_time: dateTime,
//         temp: temp,
//         weather: weather,
//         clouds_all: clouds
//     };

//     const button = document.querySelector(".btn-predict");
//     button.innerText = "⏳ Predicting...";
//     button.disabled = true;

//     try {
//         const response = await fetch("http://127.0.0.1:5000/predict", {
//             method: "POST",
//             headers: {
//                 "Content-Type": "application/json"
//             },
//             body: JSON.stringify(payload)
//         });

//         const result = await response.json();

//         if (result.error) {
//             alert("Error: " + result.error);
//             return;
//         }

//         showResult(result);

//     } catch (error) {
//         alert("❌ Backend not running.\n\nRun:\ncd backend\npython app.py");
//         console.error(error);
//     } finally {
//         button.innerText = "🔮 Predict Traffic";
//         button.disabled = false;
//     }
// });


// ===============================
// CONFIGURATION
// ===============================
// const API_URL = "http://127.0.0.1:5000";

// console.log("🚦 Traffic Prediction System Loaded");

// // ===============================
// // SET DEFAULT DATE/TIME
// // ===============================
// window.addEventListener("DOMContentLoaded", () => {
//     const now = new Date();
//     document.getElementById("dateTime").value = now.toISOString().slice(0, 16);
//     console.log("✅ Default date/time set");
// });

// // ===============================
// // FORM SUBMIT HANDLER
// // ===============================
// document.getElementById("predictionForm").addEventListener("submit", async function (e) {
//     e.preventDefault();

//     // Get form values
//     let dateTime = document.getElementById("dateTime").value;
//     dateTime = dateTime.replace("T", " ") + ":00";

//     const temp = Number(document.getElementById("temp").value);
//     const weatherValue = document.getElementById("weather").value;
//     const clouds = Number(document.getElementById("clouds").value);

//     // Map weather selection to text
//     const weatherMap = {
//         "0": "Clear",
//         "1": "Clouds",
//         "2": "Rain",
//         "3": "Snow"
//     };

//     const payload = {
//         date_time: dateTime,
//         temp: temp,
//         weather: weatherMap[weatherValue],
//         clouds_all: clouds
//     };

//     console.log("📤 Sending:", payload);

//     const button = document.querySelector(".btn-predict");
//     const originalText = button.innerHTML;
//     button.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Predicting...';
//     button.disabled = true;

//     try {
//         const response = await fetch(`${API_URL}/predict`, {
//             method: "POST",
//             headers: {
//                 "Content-Type": "application/json"
//             },
//             body: JSON.stringify(payload)
//         });

//         const result = await response.json();

//         if (result.error) {
//             alert("❌ Error: " + result.error);
//             console.error("Error:", result);
//             return;
//         }

//         console.log("📥 Received:", result);
//         showResult(result);

//     } catch (error) {
//         alert("❌ Backend not running!\n\nMake sure to run:\ncd backend\npython app.py");
//         console.error("Connection error:", error);
//     } finally {
//         button.innerHTML = originalText;
//         button.disabled = false;
//     }
// });

// // ===============================
// // DISPLAY RESULTS
// // ===============================
// function showResult(result) {
//     const resultCard = document.getElementById("resultsPanel");
//     resultCard.style.display = "block";

//     // Update traffic value
//     document.getElementById("resultTraffic").textContent = 
//         result.predicted_traffic.toLocaleString();

//     // Update congestion status
//     const congestionBadge = document.getElementById("congestionBadge");
//     const congestionStatus = document.getElementById("congestionStatus");
    
//     congestionStatus.textContent = result.congestion_level;
    
//     // Remove old classes
//     congestionBadge.classList.remove("low", "medium", "high");
    
//     // Add new class based on level
//     congestionBadge.classList.add(result.congestion_level.toLowerCase());

//     // Change badge icon color based on congestion
//     const badgeIcon = congestionBadge.querySelector(".badge-icon");
//     if (result.congestion_level === "Low") {
//         badgeIcon.style.background = "#d1fae5";
//         badgeIcon.style.color = "#10b981";
//     } else if (result.congestion_level === "Medium") {
//         badgeIcon.style.background = "#fef3c7";
//         badgeIcon.style.color = "#f59e0b";
//     } else {
//         badgeIcon.style.background = "#fee2e2";
//         badgeIcon.style.color = "#ef4444";
//     }

//     // Update timestamp
//     document.getElementById("timestamp").textContent = 
//         new Date().toLocaleString("en-US", {
//             month: "short",
//             day: "numeric",
//             hour: "numeric",
//             minute: "2-digit",
//             hour12: true
//         });

//     // Update other fields
//     document.getElementById("resultDate").textContent = 
//         new Date(result.date_time).toLocaleDateString("en-US", {
//             month: "short",
//             day: "numeric",
//             year: "numeric"
//         });
    
//     document.getElementById("resultModel").textContent = result.model;
    
//     document.getElementById("resultConfidence").textContent = "92%";

//     // Smooth scroll to results
//     resultCard.scrollIntoView({ 
//         behavior: "smooth", 
//         block: "nearest" 
//     });

//     console.log("✅ Results displayed");
// }

// // ===============================
// // PRESET BUTTONS
// // ===============================
// document.querySelectorAll(".preset-btn").forEach(btn => {
//     btn.addEventListener("click", function() {
//         const preset = this.getAttribute("data-preset");
        
//         const now = new Date();
        
//         if (preset === "morning") {
//             now.setHours(8, 0, 0, 0);
//             document.getElementById("temp").value = 18;
//             document.getElementById("weather").value = "0";
//             document.getElementById("clouds").value = 30;
//             console.log("📅 Preset: Morning Rush");
//         } else if (preset === "evening") {
//             now.setHours(17, 0, 0, 0);
//             document.getElementById("temp").value = 22;
//             document.getElementById("weather").value = "0";
//             document.getElementById("clouds").value = 40;
//             console.log("📅 Preset: Evening Rush");
//         } else if (preset === "night") {
//             now.setHours(2, 0, 0, 0);
//             document.getElementById("temp").value = 12;
//             document.getElementById("weather").value = "0";
//             document.getElementById("clouds").value = 20;
//             console.log("📅 Preset: Night Time");
//         }
        
//         document.getElementById("dateTime").value =
//         new Date().toISOString().replace("Z", "");

//     });
// });


// const API_URL = "http://127.0.0.1:5000";

// console.log("🚦 Traffic Prediction System Loaded");

// // ===============================
// // SET DEFAULT DATE/TIME
// // ===============================
// window.addEventListener("DOMContentLoaded", () => {
//     const now = new Date();
//     document.getElementById("dateTime").value = now.toISOString().slice(0, 16);
//     console.log("✅ Default date/time set");
// });

// // ===============================
// // FORM SUBMIT HANDLER
// // ===============================
// document.getElementById("predictionForm").addEventListener("submit", async function (e) {
//     e.preventDefault();

//     // Get form values
//     let dateTime = document.getElementById("dateTime").value;
//     dateTime = dateTime.replace("T", " ") + ":00";

//     const temp = Number(document.getElementById("temp").value);
//     const weatherValue = document.getElementById("weather").value;
//     const clouds = Number(document.getElementById("clouds").value);

//     // Map weather selection to text
//     const weatherMap = {
//         "0": "Clear",
//         "1": "Clouds",
//         "2": "Rain",
//         "3": "Snow"
//     };

//     const payload = {
//         date_time: dateTime,
//         temp: temp,
//         weather: weatherMap[weatherValue],
//         clouds_all: clouds
//     };

//     console.log("📤 Sending:", payload);

//     const button = document.querySelector(".btn-predict");
//     const originalText = button.innerHTML;
//     button.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Predicting...';
//     button.disabled = true;

//     try {
//         const response = await fetch(`${API_URL}/predict`, {
//             method: "POST",
//             headers: {
//                 "Content-Type": "application/json"
//             },
//             body: JSON.stringify(payload)
//         });

//         const result = await response.json();

//         if (result.error) {
//             alert("❌ Error: " + result.error);
//             console.error("Error:", result);
//             return;
//         }

//         console.log("📥 Received:", result);
//         showResult(result);

//     } catch (error) {
//         alert("❌ Backend not running!\n\nMake sure to run:\ncd backend\npython app.py");
//         console.error("Connection error:", error);
//     } finally {
//         button.innerHTML = originalText;
//         button.disabled = false;
//     }
// });

// // ===============================
// // DISPLAY RESULTS
// // ===============================
// function showResult(result) {
//     const resultCard = document.getElementById("resultsPanel");
//     resultCard.style.display = "block";

//     // -------------------------------
//     // Prediction Results (Right Panel)
//     // -------------------------------
//     document.getElementById("resultTraffic").textContent =
//         result.predicted_traffic.toLocaleString();

//     const congestionBadge = document.getElementById("congestionBadge");
//     const congestionStatus = document.getElementById("congestionStatus");

//     congestionStatus.textContent = result.congestion_level;

//     congestionBadge.classList.remove("low", "medium", "high");
//     congestionBadge.classList.add(result.congestion_level.toLowerCase());

//     // const badgeIcon = congestionBadge.querySelector(".badge-icon");
//     // if (result.congestion_level === "Low") {
//     //     badgeIcon.style.background = "#d1fae5";
//     //     badgeIcon.style.color = "#10b981";
//     // } else if (result.congestion_level === "Medium") {
//     //     badgeIcon.style.background = "#fef3c7";
//     //     badgeIcon.style.color = "#f59e0b";
//     // } else {
//     //     badgeIcon.style.background = "#fee2e2";
//     //     badgeIcon.style.color = "#ef4444";
//     // }
// //     const badgeIcon = congestionBadge.querySelector(".badge-icon");
// // const level = result.congestion_level.trim().toLowerCase();

// // if (level === "low") {
// //     badgeIcon.style.backgroundColor = "#dcfce7";
// //     badgeIcon.style.color = "#16a34a";
// // }
// // else if (level === "medium") {
// //     badgeIcon.style.backgroundColor = "#fef9c3";
// //     badgeIcon.style.color = "#ca8a04";
// // }
// // else if (level === "high") {
// //     badgeIcon.style.backgroundColor = "#fee2e2";
// //     badgeIcon.style.color = "#dc2626";
// // }
// const badgeIcon = congestionBadge.querySelector(".badge-icon");
// const icon = badgeIcon.querySelector("i"); // 👈 IMPORTANT
// const level = result.congestion_level.trim().toLowerCase();

// if (level === "low") {
//     badgeIcon.style.backgroundColor = "#dcfce7"; // light green bg
//     icon.style.color = "#16a34a";                 // green dot
// }
// else if (level === "medium") {
//     badgeIcon.style.backgroundColor = "#fef9c3"; // light yellow bg
//     icon.style.color = "#ca8a04";                 // yellow dot
// }
// else if (level === "high") {
//     badgeIcon.style.backgroundColor = "#fee2e2"; // light red bg
//     icon.style.color = "#dc2626";                 // red dot
// }

//     // -------------------------------
//     // ✅ TOP SUMMARY CARDS (NEW)
//     // -------------------------------

//     // Update Average Traffic (Top Card)
//     document.getElementById("avgTraffic").textContent =
//         result.predicted_traffic.toLocaleString();

//     // Update Congestion Level (Top Card)
//     const topCongestion = document.getElementById("topCongestion");
//     topCongestion.textContent = result.congestion_level;

//     if (result.congestion_level === "Low") {
//         topCongestion.style.color = "#16a34a";
//     } else if (result.congestion_level === "Medium") {
//         topCongestion.style.color = "#f59e0b";
//     } else {
//         topCongestion.style.color = "#dc2626";
//     }

//     // -------------------------------
//     // Other Info
//     // -------------------------------
//     document.getElementById("timestamp").textContent =
//         new Date().toLocaleString("en-US", {
//             month: "short",
//             day: "numeric",
//             hour: "numeric",
//             minute: "2-digit",
//             hour12: true
//         });

//     document.getElementById("resultDate").textContent =
//         new Date(result.date_time).toLocaleDateString("en-US", {
//             month: "short",
//             day: "numeric",
//             year: "numeric"
//         });

//     document.getElementById("resultModel").textContent = result.model;
//     document.getElementById("resultConfidence").textContent = "92%";

//     resultCard.scrollIntoView({
//         behavior: "smooth",
//         block: "nearest"
//     });

//     console.log("✅ Results displayed & dashboard updated");
// }

// // ===============================
// // PRESET BUTTONS
// // ===============================
// document.querySelectorAll(".preset-btn").forEach(btn => {
//     btn.addEventListener("click", function () {
//         const preset = this.getAttribute("data-preset");
//         const now = new Date();

//         if (preset === "morning") {
//             now.setHours(8, 0, 0, 0);
//             document.getElementById("temp").value = 18;
//             document.getElementById("weather").value = "0";
//             document.getElementById("clouds").value = 30;
//         } else if (preset === "evening") {
//             now.setHours(17, 0, 0, 0);
//             document.getElementById("temp").value = 22;
//             document.getElementById("weather").value = "0";
//             document.getElementById("clouds").value = 40;
//         } else if (preset === "night") {
//             now.setHours(2, 0, 0, 0);
//             document.getElementById("temp").value = 12;
//             document.getElementById("weather").value = "0";
//             document.getElementById("clouds").value = 20;
//         }

//         document.getElementById("dateTime").value =
//             new Date().toISOString().slice(0, 16);
//     });
// });
const API_URL = "http://127.0.0.1:5000";

console.log("Traffic Prediction System Loaded");

// ===============================
// SET DEFAULT DATE/TIME
// ===============================
window.addEventListener("DOMContentLoaded", () => {
    const now = new Date();
    document.getElementById("dateTime").value =
        now.toISOString().slice(0, 16);
});

// ===============================
// FORM SUBMIT HANDLER
// ===============================
document.getElementById("predictionForm").addEventListener("submit", async function (e) {
    e.preventDefault();

    let dateTime = document.getElementById("dateTime").value;
    dateTime = dateTime.replace("T", " ") + ":00";

    const temp = Number(document.getElementById("temp").value);
    const weatherValue = document.getElementById("weather").value;
    const clouds = Number(document.getElementById("clouds").value);

    const weatherMap = {
        "0": "Clear",
        "1": "Clouds",
        "2": "Rain",
        "3": "Snow"
    };

    const payload = {
        date_time: dateTime,
        temp: temp,
        weather: weatherMap[weatherValue],
        clouds_all: clouds
    };

    console.log("Sending payload:", payload);

    const button = document.querySelector(".btn-predict");
    const originalText = button.innerHTML;
    button.innerHTML = "Predicting...";
    button.disabled = true;

    try {
        const response = await fetch(`${API_URL}/predict`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload)
        });

        const result = await response.json();

        if (result.error) {
            alert(result.error);
            return;
        }

        showResult(result);

    } catch (err) {
        alert("Backend not running.\nRun:\ncd backend\npython app.py");
        console.error(err);
    } finally {
        button.innerHTML = originalText;
        button.disabled = false;
    }
});

// ===============================
// DISPLAY RESULTS
// ===============================
function showResult(result) {

    const resultCard = document.getElementById("resultsPanel");
    resultCard.style.display = "block";

    // Traffic value
    document.getElementById("resultTraffic").textContent =
        result.predicted_traffic.toLocaleString();

    // Congestion badge
    const congestionBadge = document.getElementById("congestionBadge");
    const badgeIcon = congestionBadge.querySelector(".badge-icon");
    const icon = badgeIcon.querySelector("i");

    const level = result.congestion_level.trim().toLowerCase();
    document.getElementById("congestionStatus").textContent =
        result.congestion_level;

    if (level === "low") {
        badgeIcon.style.backgroundColor = "#dcfce7";
        icon.style.color = "#16a34a";
    } else if (level === "medium") {
        badgeIcon.style.backgroundColor = "#fef9c3";
        icon.style.color = "#ca8a04";
    } else {
        badgeIcon.style.backgroundColor = "#fee2e2";
        icon.style.color = "#dc2626";
    }

    // ===============================
    // TOP SUMMARY CARDS
    // ===============================
    document.getElementById("avgTraffic").textContent =
        result.predicted_traffic.toLocaleString();

    const topCongestion = document.getElementById("topCongestion");
    topCongestion.textContent = result.congestion_level;
    topCongestion.style.color =
        level === "low" ? "#16a34a" :
        level === "medium" ? "#f59e0b" :
                             "#dc2626";

    // Other info
    document.getElementById("timestamp").textContent =
        new Date().toLocaleString();

    document.getElementById("resultDate").textContent =
        new Date(result.date_time).toLocaleDateString();

    document.getElementById("resultModel").textContent = result.model;
    document.getElementById("resultConfidence").textContent = "Estimated";

    resultCard.scrollIntoView({ behavior: "smooth" });

    console.log("Dashboard updated");
}

// ===============================
// PRESET BUTTONS
// ===============================
document.querySelectorAll(".preset-btn").forEach(btn => {
    btn.addEventListener("click", function () {

        const preset = this.dataset.preset;
        const now = new Date();

        if (preset === "morning") {
            now.setHours(8, 0, 0, 0);
            document.getElementById("temp").value = 18;
            document.getElementById("weather").value = "0";
            document.getElementById("clouds").value = 30;
        }
        else if (preset === "evening") {
            now.setHours(17, 0, 0, 0);
            document.getElementById("temp").value = 22;
            document.getElementById("weather").value = "0";
            document.getElementById("clouds").value = 40;
        }
        else if (preset === "night") {
            now.setHours(2, 0, 0, 0);
            document.getElementById("temp").value = 12;
            document.getElementById("weather").value = "0";
            document.getElementById("clouds").value = 20;
        }

        // IMPORTANT FIX
        document.getElementById("dateTime").value =
            now.toISOString().slice(0, 16);
    });
});
