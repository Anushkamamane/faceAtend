document.addEventListener("DOMContentLoaded", () => {
    const startBtn = document.getElementById("startBtn");
    const stopBtn = document.getElementById("stopBtn");
    const videoFeed = document.getElementById("videoFeed");
    const attendanceTable = document.getElementById("attendanceTable").querySelector("tbody");

    let cameraActive = false;
    let refreshInterval = null;

    // Start Camera
    startBtn.addEventListener("click", () => {
        if (!cameraActive) {
            videoFeed.src = "/video_feed";
            cameraActive = true;
            startBtn.disabled = true;
            stopBtn.disabled = false;
            fetchAttendance();
            refreshInterval = setInterval(fetchAttendance, 5000); // refresh every 5s
        }
    });

    // Stop Camera
    stopBtn.addEventListener("click", () => {
        if (cameraActive) {
            videoFeed.src = "";
            cameraActive = false;
            startBtn.disabled = false;
            stopBtn.disabled = true;
            clearInterval(refreshInterval);
        }
    });

    // Fetch attendance records
    async function fetchAttendance() {
        try {
            const response = await fetch("/get_attendance");
            const data = await response.json();
            attendanceTable.innerHTML = "";
            data.forEach(row => {
                const tr = document.createElement("tr");
                tr.innerHTML = `<td>${row.Name}</td><td>${row.Time}</td>`;
                attendanceTable.appendChild(tr);
            });
        } catch (error) {
            console.error("Error fetching attendance:", error);
        }
    }
});
