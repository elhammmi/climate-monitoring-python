    
const measurements = [
    {
        id: "outside-temperature",
        name: "Outside Temperature",
        unit: "°C",
        icon: "bi-cloud-sun",
        color: "primary",
        url: "/api/temperature/outside/latest"
    },
    {
        id: "inside-temperature",
        name: "Inside Temperature",
        unit: "°C",
        icon: "bi-thermometer-half",
        color: "warning",
        url: "/api/temperature/inside/latest"
    },
    {
        id: "inside-humidity",
        name: "Indoor Humidity",
        unit: "%",
        icon: "bi-droplet",
        color: "info",
        url: "/api/humidity/inside/latest"
    },
    {
        id: "inside-pressure",
        name: "Indoor Pressure",
        unit: "hPa",
        icon: "bi-speedometer2",
        color: "success",
        url: "/api/pressure/inside/latest"
    }
];

const container = document.getElementById("measurementCards");

const lastUpdated = document.getElementById("lastUpdated");

let isRefreshing = false;


// Create cards
function createCards() {

    measurements.forEach(measurement => {

        const column = document.createElement("div");

        column.className = "col-12 col-sm-6 col-xl-3";

        column.innerHTML = `
            <div class="card shadow-sm h-100 rounded-4
                        border-0 border-top border-4
                        border-${measurement.color}">

                <div class="card-body p-4">

                    <i class="bi ${measurement.icon}
                              fs-1 text-${measurement.color}">
                    </i>

                    <h5 class="card-title mt-3">
                        ${measurement.name}
                    </h5>

                    <div class="my-4">

                        <span id="${measurement.id}-value"
                              class="display-6 fw-bold">
                            --
                        </span>

                        <span class="fs-5 text-secondary">
                            ${measurement.unit}
                        </span>

                    </div>

                    <span id="${measurement.id}-status"
                          class="badge text-bg-secondary">
                        Waiting
                    </span>

                    <hr>

                    <div class="small text-secondary text-break">

                        <div id="${measurement.id}-device">
                            Sensor: --
                        </div>

                        <div id="${measurement.id}-timestamp"
                             class="mt-2">
                            Updated: --
                        </div>

                    </div>

                </div>

            </div>
        `;

        container.appendChild(column);
    });
}


// Update status
function setStatus(id, message, color) {

    const element = document.getElementById(`${id}-status`);

    element.textContent = message;
    element.className = `badge text-bg-${color}`;
}


// Get latest measurement
async function fetchMeasurement(measurement) {

    const valueElement = document.getElementById(
        `${measurement.id}-value`
    );

    const deviceElement = document.getElementById(
        `${measurement.id}-device`
    );

    const timestampElement = document.getElementById(
        `${measurement.id}-timestamp`
    );

    try {

        const response = await fetch(measurement.url);

        if (response.status === 404) {

            valueElement.textContent = "--";
            deviceElement.textContent = "Sensor: --";
            timestampElement.textContent = "Updated: --";

            setStatus(measurement.id, "No data", "secondary");

            return;
        }

        if (!response.ok) {
            throw new Error(`HTTP ${response.status}`);
        }

        const data = await response.json();

        valueElement.textContent = data.value;
        deviceElement.textContent = `Sensor: ${data.deviceId}`;
        timestampElement.textContent = `Updated: ${data.timestamp}`;

        setStatus(measurement.id, "Data available", "success");

    } catch (error) {

        setStatus(measurement.id, "Unavailable", "danger");

        console.error(error);
    }
}


// Refresh dashboard
async function refreshDashboard() {
   
        await Promise.all(
            measurements.map(fetchMeasurement)
        );

        lastUpdated.textContent =
            `Last checked: ${new Date().toLocaleTimeString()}`;

    
}


// Initialize dashboard
createCards();

refreshDashboard();



setInterval(refreshDashboard, 10000);
